# from dotenv import load_dotenv
# from langchain_core.prompts import PromptTemplate
# from langchain_openai import ChatOpenAI



# load_dotenv()


# def main():
#     print("Hello from langchain-course!")
#     information = """
#     Elon Reeve Musk was born on June 28, 1971, in Pretoria, South Africa's administrative capital.[2][3] He is of British and Pennsylvania Dutch ancestry.[4][5] His mother, Maye (née Haldeman), is a model and dietitian born in Saskatchewan, Canada, and raised in South Africa.[6][7][8] Musk therefore holds both South African and Canadian citizenship from birth.[9] His father, Errol Musk, is a South African electromechanical engineer, pilot, sailor, consultant, emerald dealer, and property developer, who partly owned a rental lodge at Timbavati Private Nature Reserve. His maternal grandfather, Joshua N. Haldeman, who died in a plane crash when Elon was a toddler, was an American-born Canadian chiropractor, aviator and political activist in the Technocracy movement[14][15] who moved to South Africa in 1950.[16] Haldeman's anti-government, anti-democratic and conspiracist views, which included the promotion of far-right antisemitic conspiracy theories,[17][18] "fanatical" support of apartheid,[18] and according to Errol Musk, support of Nazism,[16] have been suggested as an influence on Elon.[19][20][21][22] During his childhood, Elon was told stories by his grandmother of Haldeman's travels and exploits, and Elon has suggested that all of Haldeman's descendants have his "desire for adventure, exploration – doing crazy things" 
#     """
  
#     Summary_template = """
#     given the information {information} about a person, please write a short summary of the person.
#     Summary:
#     """

#     summary_prompt_template = PromptTemplate(
#     input_variables = ["information"],
#     template = Summary_template
#     )
#     llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
#     chain = summary_prompt_template | llm
#     response = chain.invoke(input={"information": information})
#     print(response.content)

# if __name__ == "__main__":
#     main()

from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
# 1. Changed the import from langchain_openai to langchain_google_genai
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_ollama import ChatOllama

load_dotenv()


def main():
    print("Hello from langchain-course!")
    information = """
    Elon Reeve Musk was born on June 28, 1971, in Pretoria, South Africa's administrative capital.[2][3] He is of British and Pennsylvania Dutch ancestry.[4][5] His mother, Maye (née Haldeman), is a model and dietitian born in Saskatchewan, Canada, and raised in South Africa.[6][7][8] Musk therefore holds both South African and Canadian citizenship from birth.[9] His father, Errol Musk, is a South African electromechanical engineer, pilot, sailor, consultant, emerald dealer, and property developer, who partly owned a rental lodge at Timbavati Private Nature Reserve. His maternal grandfather, Joshua N. Haldeman, who died in a plane crash when Elon was a toddler, was an American-born Canadian chiropractor, aviator and political activist in the Technocracy movement[14][15] who moved to South Africa in 1950.[16] Haldeman's anti-government, anti-democratic and conspiracist views, which included the promotion of far-right antisemitic conspiracy theories,[17][18] "fanatical" support of apartheid,[18] and according to Errol Musk, support of Nazism,[16] have been suggested as an influence on Elon.[19][20][21][22] During his childhood, Elon was told stories by his grandmother of Haldeman's travels and exploits, and Elon has suggested that all of Haldeman's descendants have his "desire for adventure, exploration – doing crazy things" 
    """
  
    Summary_template = """
    given the information {information} about a person, please write a short summary of the person.
    Summary:
    """

    summary_prompt_template = PromptTemplate(
        input_variables=["information"],
        template=Summary_template
    )
    
    # 2. Replaced ChatOpenAI with ChatGoogleGenerativeAI
    # Make sure to replace YOUR_ACTUAL_GEMINI_KEY_HERE with your key from Google AI Studio
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash", 
        temperature=0,
        google_api_key="AIzaSyD0HI4F_JBimJU8ed_6WUjCSXRhb95eelU")

    # llm = ChatOllama(temperature = 0, model="gemma3:270m")
    
    chain = summary_prompt_template | llm
    response = chain.invoke(input={"information": information})
    print(response.content)

if __name__ == "__main__":
    main()