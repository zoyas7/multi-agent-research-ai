from pipeline import run_research_pipeline


def main():

    topic = input(
        "\nEnter Research Topic: "
    )

    if not topic.strip():

        print("Please enter a valid topic.")
        return

    run_research_pipeline(topic)


if __name__ == "__main__":

    main()