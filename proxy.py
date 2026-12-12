import http.server
import json
import urllib.request

# This script demonstrates how local model runners (like Ollama or vLLM)
# act as a proxy bridge for OpenAI-compatible endpoints when configuring
# custom Base URLs in editors like Cursor, ensuring headers and routes match.

PORT = 11434

class CustomModelHandler(http.server.BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path == "/v1/chat/completions":
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length)
            data = json.loads(body.decode('utf-8'))

            print(f"[Base URL Intercepted] Model requested: {data.get('model')}")

            # Mocking OpenAI response format for local model compatibility
            response = {
                "id": "chatcmpl-local",
                "object": "chat.completion",
                "created": 1234567890,
                "model": data.get('model', 'local-model'),
                "choices": [{
                    "index": 0,
                    "message": {
                        "role": "assistant",
                        "content": "Hello! This response came through your custom Base URL configuration."
                    },
                    "finish_reason": "stop"
                }]
            }

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(response).encode('utf-8'))
        else:
            self.send_response(404)
            self.end_headers()

if __name__ == " == "__main__":
    server = http.server.HTTPServer(('127.0.0.1', PORT), CustomModelHandler)
    print(f"Local AI endpoint running at http://127.0.0.1:{PORT}/v1")
    print("Use this Base URL in your editor's custom model settings.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
