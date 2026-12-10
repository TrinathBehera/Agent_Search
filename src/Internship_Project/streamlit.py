import streamlit as st
import requests
import pandas as pd

API_URL = "http://localhost:8000"

st.title("I am your helpful assistant")

prompt = st.text_input("Search_Bar")

if st.button("Create Item"):

    try:
        response = requests.post(
            f"{API_URL}/prompts",
            json={"prompt": prompt},
            timeout=60
        )

        if response.status_code == 200:

            data = response.json()

            st.success("Response generated successfully!")

            result = data["response"]

            # JSON to DataFrame
            if isinstance(result, list):
                df = pd.DataFrame(result)

            elif isinstance(result, dict):
                df = pd.DataFrame([result])

            else:
                st.write(result)
                df = None

            if df is not None:
                st.dataframe(df, use_container_width=True)

        else:
            st.error(response.json().get("detail", "Something went wrong"))

    except requests.exceptions.ConnectionError:
        st.error("FastAPI server is not running.")

    except requests.exceptions.Timeout:
        st.error("Request timed out.")

    except Exception as e:
        st.error(f"Error: {e}")    

  