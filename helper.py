def prepare_chat_history(messages):
    
    # creating history for all chat
    # example:-
    # user:m1
    # model:m2
    # user:m3 ...
    
    history=[
        {
        'role':'user' if message['role']=='user' else 'model',
        'parts':[{"text": message["content"]}]
        
        }
        for message in messages
    ]

    return history
def stream_answer(client,history,model):
    #used to recieve the answer
    
    response_stream=client.models.generate_content_stream(
        model=model,
        contents=history
    )
    for chunk in response_stream:
        if chunk.text:
            yield chunk.text