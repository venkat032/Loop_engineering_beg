from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

target_score=90
max_iterations=5

question="what is india"

answer = ""

feedback = ""

for iteration in range(max_iterations):
    if answer == "":
        prompt = f"""
        Answer this question:

            {question}
        """
    else:
        prompt = f"""
        Improve this answer using the feedback.

        Current Answer:
        {answer}

        Feedback:
        {feedback}
        """

    # This runs every iteration ✅
    response = client.responses.create(
        model="gpt-5",
        input=prompt
    )

    answer = response.output_text


    evaluation = client.responses.create(
        model= "gpt-5",
        input=f"""
        Your are an expert scoring reviewer.

        score this asnwer from 0-100 .

        return in json formart only 
        {{
        "score":number,
        "feedback":"text"
        }}
        answer : {answer}
        """
    )

    result = eval(evaluation.output_text)

    score = result["score"]
    feedback=result["feedback"]

    print(f"iteration{iteration+1}")
    print(score)
    print("feedback:",feedback)
    print("_"*50)


    if score>= target_score:
        break

print("\n final answer:")
print(answer)