#!/usr/bin/env python
import sys


def run_onboarding():
    """
    Phase 1: Interactive chat-based onboarding.
    Collects user preferences and creates a recurring Google Calendar event.
    """
    from newsai_newsletter.flows.onboarding_flow import OnboardingFlow
    OnboardingFlow().kickoff()


def run_newsletter():
    """
    Phase 2: Run newsletter flow locally with a mock calendar trigger payload.
    Use this for testing before deploying to CrewAI Enterprise.
    """
    from newsai_newsletter.flows.newsletter_flow import NewsletterFlow

    mock_payload = {
        "summary": "Newsletter - Test User",
        "description": (
            "NEWSLETTER_CONFIG\n"
            "interests=AI, Machine Learning, Technology\n"
            "tone=professional\n"
            "depth=detailed\n"
            "email=test@example.com\n"
            "avoid=politics"
        ),
        "attendees": [{"email": "test@example.com"}],
    }

    NewsletterFlow().kickoff(inputs={"crewai_trigger_payload": mock_payload})


def run_with_trigger():
    """
    Phase 2: Entry point for CrewAI Enterprise Google Calendar trigger.
    The platform passes the calendar event payload automatically.
    Enabled via: CrewAI AMP -> Deployment -> Triggers -> Google Calendar.
    """
    import json
    from newsai_newsletter.flows.newsletter_flow import NewsletterFlow

    payload = {}
    if len(sys.argv) > 2:
        try:
            payload = json.loads(sys.argv[2])
        except json.JSONDecodeError:
            print("Warning: could not parse trigger payload from argv")

    NewsletterFlow().kickoff(inputs={"crewai_trigger_payload": payload})


def train():
    """Train the newsletter crew for a given number of iterations."""
    inputs = {
        "interests": "AI, Technology",
        "tone": "professional",
        "depth": "detailed",
        "avoid": "",
    }
    try:
        from newsai_newsletter.crews.newsletter.crew import NewsletterCrew
        NewsletterCrew().crew().train(
            n_iterations=int(sys.argv[1]),
            filename=sys.argv[2],
            inputs=inputs,
        )
    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")


def replay():
    """Replay the newsletter crew execution from a specific task."""
    try:
        from newsai_newsletter.crews.newsletter.crew import NewsletterCrew
        NewsletterCrew().crew().replay(task_id=sys.argv[1])
    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")


def test():
    """Test the newsletter crew execution and return the results."""
    inputs = {
        "interests": "AI, Technology",
        "tone": "professional",
        "depth": "detailed",
        "avoid": "",
    }
    try:
        from newsai_newsletter.crews.newsletter.crew import NewsletterCrew
        NewsletterCrew().crew().test(
            n_iterations=int(sys.argv[1]),
            openai_model_name=sys.argv[2],
            inputs=inputs,
        )
    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: main.py <command> [<args>]")
        print("Commands:")
        print("  onboarding       - Phase 1: chat onboarding + create Calendar schedule")
        print("  newsletter       - Phase 2: run newsletter flow with mock payload")
        print("  run_with_trigger - Phase 2: run newsletter flow with real trigger payload")
        print("  train            - Train the newsletter crew")
        print("  replay           - Replay a crew execution")
        print("  test             - Test the newsletter crew")
        sys.exit(1)

    command = sys.argv[1]
    if command == "onboarding":
        run_onboarding()
    elif command == "newsletter":
        run_newsletter()
    elif command == "run_with_trigger":
        run_with_trigger()
    elif command == "train":
        train()
    elif command == "replay":
        replay()
    elif command == "test":
        test()
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)
