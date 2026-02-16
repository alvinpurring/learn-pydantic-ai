## What makes an agent?
- Definition <br>
    An agent is a system that operates autonomously using an AI model. It performs specific tasks with minimal human intervention and can execute actions based on defined objectives.
- Difference Between a Simple LLM and an Agent <br>
    A simple LLM (Large Language Model) primarily handles conversations between the user and the system without using external tools or functions. In contrast, an agent is integrated with tools and functions, enabling it to perform more complex tasks, execute actions, and provide greater practical value beyond basic conversational responses.

## How Does LLM Work
- Basic Architecture <br>
    The basic architecture can be seen in this link (https://www.deepchecks.com/wp-content/uploads/2023/12/transformer-architecture.jpg). Generally, it takes 3 main parts, input -> process -> output.
    - input : The process begins with raw text data. This text is first tokenized, meaning it is broken down into smaller units (words or subwords) and converted into tokens that act as identifiers. These tokens are then transformed into numerical representations through an embedding process, which maps each token into a meaningful vector of numbers. After embedding, the vectors are passed into the self-attention mechanism, which forms the core of the Transformer architecture. Although Transformers were inspired by earlier models such as Recurrent Neural Networks (RNNs)—which process sequences using a feedback loop where outputs are reused as inputs for the next step—they differ significantly. Unlike RNNs, Transformers process all tokens in parallel rather than sequentially.
    - process : In the Transformer architecture, the self-attention mechanism analyzes the relationships between all words in the sequence. Each word is represented as a vector, and attention weights determine how much focus should be given to other words in the sentence. The model typically consists of multiple stacked Transformer blocks. Each block refines the representation of the input text, allowing the system to better understand context and relationships. The processed representations are then used to predict the next word or generate contextually appropriate text.
    - output : before giving the output. There should be an activation function called softmax where giving proper values after getting several transformer blocks.

## What's structured output?
- Definition and benefits <br>
    Structured outputs means an control/maintain outputs/responses that follow the designated schema/defined format rather that free-text. The benefits by doing this procedure are:
    - Easy to parse (e.g based on JSON format)
    - Universal form that can be used by any technologies
    - safe type, means it can improve codebase understanding during debugging as well.
- How did we control LLM output pre-structured output era when we wanted JSON? <br>
    According to my understanding after reading several examples, it seems that the pre-structured output still using human prompt to provide requirements correspond to the expectation results (prompt tricks). However, it's not ended to the prompt matters, somehow, engineers need to do the follow-up post-processing to ensure the output fulfilled the requirements (Backend purpose). For example, when we want to obtain output such as
    ```
    {
        "name":string,
        "age":number
    }
    ```
    during pre-structured output, engineer will do prompt trick such 
    ```
    Return ONLY valid JSON.
    Do not include explanation.
    Do not include markdown.
    No backticks.
    No comments.

    ```
    The problems come when the output not actually (promising) provide the expected results, but somehow, we can obtain different shape of responses such as
    ```
    Here is the JSON you requested:

    {
        "name": "Alvin",
        "age": 40
    }

    or

    {
        "name":"Alvin",
        "age":"40 years old"
    }
    ```
- Compare: prompt engineering/few-shot examples vs native structured output <br>
    According to my current understanding, at least there are 4 important factors to be compared:
    - Valid JSON <br>
        prompt engineering : not safe and cannot guarantee obtain the expected results;
        native structured output : guantee and safe
    - Type Safety <br>
        prompt enginering : can hallucinate the types;
        native structured output : enforced by schema (pydantic in python)
    - Backend complexity <br>
        prompt engineering : overwhelming;
        native structured output : low complexity
    - Retry
        prompt engineering : often since the results sometimes not as expected;
        native structured output : rare (not often as prompt engineering)