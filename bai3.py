import streamlit as st
import google.generativeai as genai

# 1. Cấu hình AI - NHỚ DÁN KEY THẬT VÀO ĐÂY NHA
API_KEY = "AIzaSy..." 

genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

def main():
    st.title("AI Tạo Đề Thi Trắc Nghiệm 📝")

    input_text = st.text_area("Dán nội dung bài học vào đây:", height=250)
    num_questions = st.select_slider("Số lượng câu hỏi:", options=[3, 5, 10])

    if st.button("Bắt đầu tạo đề thi"):
        if input_text:
            with st.spinner('Đang soạn câu hỏi...'):
                try:
                    prompt = f"Dựa vào nội dung: '{input_text}', hãy tạo {num_questions} câu hỏi trắc nghiệm tiếng Việt, có đáp án A B C D và đáp án đúng."
                    response = model.generate_content(prompt)
                    st.markdown(response.text)
                except Exception as e:
                    st.error(f"Lỗi: {e}")
        else:
            st.warning("Dán văn bản vào đã nhé!")

if __name__ == "__main__":
    main()