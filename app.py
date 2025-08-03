import gradio as gr
import requests

def show_main_form(email, phone):
    return gr.update(visible=True)

def send_topic(topic, number, email, phone):
    try:
        number = int(number)
    except ValueError:
        return "❌ 'Number of Results' must be an integer."

    payload = {
        "topic": topic,
        "number": number,
        "email": email,
        "phone": phone
    }

    url = "https://derp-24000.app.n8n.cloud/webhook/research-summary"
    
    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
        data = response.json()
        return f"The Literature review has been sent to your email and whatsapp number"
    except requests.exceptions.RequestException as e:
        return f"❌ Request failed: {e}"
    except ValueError:
        return f"❌ Server returned invalid JSON: {response.text}"

with gr.Blocks() as demo:
    gr.Markdown("## Step 1: Enter Your Contact Info")

    with gr.Row():
        email_input = gr.Textbox(label="Email")
        phone_input = gr.Textbox(label="Phone Number")

    continue_button = gr.Button("Continue")

    # Main form (initially hidden)
    with gr.Column(visible=False) as main_form:
        gr.Markdown("## Step 2: Enter Your Query")
        topic_input = gr.Textbox(label="Topic")
        number_input = gr.Number(label="Number of Results", precision=0)
        output = gr.Textbox(label="Output", lines=4)
        submit = gr.Button("Submit")

    # Show main form on continue
    continue_button.click(
        fn=show_main_form,
        inputs=[email_input, phone_input],
        outputs=[main_form]
    )

    submit.click(
        fn=send_topic,
        inputs=[topic_input, number_input, email_input, phone_input],
        outputs=output
    )

demo.launch()
