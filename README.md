## Create a .env file and add you api key 
```
API_KEY=<api_key>
```

## Comamnd to run the application 

```
uvicorn main:app --reload
```

## Access the application on 
```
http://127.0.0.1:8000 
```

## Accessible Endpoint 

| Endpoint       | HTTP Method | Purpose                    |
|----------------|-------------|----------------------------|
| `/`            | GET         | Welcome message            |
| `/chat/`       | POST        | Send a message to chatbot  |
| `/docs`        | GET         | Swagger API documentation  |
| `/openapi.json`| GET         | API specification          |