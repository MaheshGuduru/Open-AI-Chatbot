#!/usr/bin/env python
# coding: utf-8

# In[3]:

import os
import tkinter as tk
import openai

# Read OpenAI API key from environment variable
openai.api_key = os.getenv("OPENAI_API_KEY")

if not openai.api_key:
    raise RuntimeError("OPENAI_API_KEY not set. Please set it before running the app.")



# In[4]:


# Generate a response using OpenAI GPT-3
def generate_response(user_input):
    try:
        messages = [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": user_input}
        ]
        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",  
            messages=messages,
            max_tokens=1024
        )
        # Accessing the message content correctly
        return response.choices[0].message.content
    except Exception as e:
        return f"An error occurred: {e}"

# GUI interface
def display_response():
    input_text = input_field.get()
    response = generate_response(input_text)
    output_field.config(state='normal')
    output_field.delete(1.0, tk.END)
    output_field.insert(tk.END, response)
    output_field.config(state='disabled')

# Create the main window
root = tk.Tk()
root.title("OpenAI Chatbot")
root.geometry("600x700")

# Create the input field
input_field = tk.Entry(root, font=("Arial", 14))
input_field.pack(pady=10)

# Create the submit button
submit_button = tk.Button(root, text="Submit", font=("Arial", 14), command=display_response)
submit_button.pack(pady=10)

# Create the output field
output_field = tk.Text(root, font=("Arial", 14), state='disabled')
output_field.pack(pady=10)

# Start the GUI event loop
root.mainloop()


# In[ ]:




