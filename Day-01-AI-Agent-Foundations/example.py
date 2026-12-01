"""Session 1: see how a request moves through a fixed sequence of steps."""


def understand_request(request):
    return request.lower()  # delete an old user account


def choose_action(request):
    if "delete" in request:
        return "Ask a human for approval"
    return "Continue with the safe workflow"


request = understand_request("how do I reset my password?")
action = choose_action(request)
print(action)
