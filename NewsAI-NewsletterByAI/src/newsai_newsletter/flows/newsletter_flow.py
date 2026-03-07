from crewai.flow.flow import Flow, listen, start
from pydantic import BaseModel

from ..crews.newsletter.crew import NewsletterCrew


class NewsletterState(BaseModel):
    # Populated by the Google Calendar trigger payload
    crewai_trigger_payload: dict = {}

    # Parsed from the calendar event description
    user_email: str = ""
    interests: str = ""
    tone: str = "professional"
    depth: str = "detailed"
    avoid: str = ""

    newsletter_content: str = ""


class NewsletterFlow(Flow[NewsletterState]):
    """
    Phase 2: Triggered by a Google Calendar event (via CrewAI Enterprise Triggers).
    Reads the event description to extract newsletter config, generates the
    personalized newsletter, and sends it via Gmail integration.

    To enable: CrewAI AMP -> Deployment -> Triggers -> Google Calendar.
    To test locally: crewai triggers run google_calendar/event_changed
    """

    @start()
    def parse_calendar_event(self):
        payload = self.state.crewai_trigger_payload
        description = payload.get("description", "") or ""
        config = self._parse_newsletter_config(description)

        self.state.interests = config.get("interests", "")
        self.state.tone = config.get("tone", "professional")
        self.state.depth = config.get("depth", "detailed")
        self.state.avoid = config.get("avoid", "")

        # Email: prefer attendees list, fallback to config field
        attendees = payload.get("attendees", [])
        if attendees:
            self.state.user_email = attendees[0].get("email", "")
        if not self.state.user_email:
            self.state.user_email = config.get("email", "")

        print("\n" + "=" * 55)
        print("  Newsletter AI - Gerando newsletter")
        print("=" * 55)
        print(f"  Destinatario: {self.state.user_email}")
        print(f"  Interesses:   {self.state.interests}")
        print(f"  Tom:          {self.state.tone}")
        print(f"  Profundidade: {self.state.depth}")
        print("=" * 55 + "\n")

        if not self.state.interests or not self.state.user_email:
            raise ValueError(
                "Payload invalido: 'interests' e 'email' sao obrigatorios na "
                "descricao do evento no formato NEWSLETTER_CONFIG."
            )

    @listen(parse_calendar_event)
    def generate_and_send_newsletter(self):
        print("[Coletando noticias, gerando e enviando newsletter via Gmail...]\n")

        result = NewsletterCrew().crew().kickoff(
            inputs={
                "interests": self.state.interests,
                "tone": self.state.tone,
                "depth": self.state.depth,
                "avoid": self.state.avoid,
                "user_email": self.state.user_email,
            }
        )

        self.state.newsletter_content = result.raw
        print("\n[Newsletter gerada e enviada com sucesso!]\n")

    def _parse_newsletter_config(self, description: str) -> dict:
        """
        Parses the NEWSLETTER_CONFIG block from the calendar event description.

        Expected format:
            NEWSLETTER_CONFIG
            interests=AI, Machine Learning, Technology
            tone=professional
            depth=detailed
            email=user@example.com
            avoid=politics, sports
        """
        config = {}
        if "NEWSLETTER_CONFIG" not in description:
            return config

        in_config = False
        for line in description.split("\n"):
            line = line.strip()
            if line == "NEWSLETTER_CONFIG":
                in_config = True
                continue
            if in_config and "=" in line:
                key, _, value = line.partition("=")
                config[key.strip()] = value.strip()

        return config
