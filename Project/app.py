from graph import graph

from langchain_core.messages import HumanMessage

config = {

    "configurable": {

        "thread_id": "1"

    }

}

print("=" * 60)
print("AI Research Agent")
print("=" * 60)

while True:

    user = input("\nYou : ")

    if user.lower() == "exit":
        break

    events = graph.stream(

        {

            "messages": [

                HumanMessage(content=user)

            ]

        },

        config=config,

        stream_mode="values"

    )

    final = None

    for event in events:
        final = event

    print("\nAgent :")
    print(final["messages"][-1].content)