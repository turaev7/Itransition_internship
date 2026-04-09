from flask import Flask, request

app = Flask(__name__)


def calculate_gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def calculate_lcm(a, b):
    if a == 0 or b == 0:
        return 0
    return (a * b) // calculate_gcd(a, b)


@app.route("/durbekturayev007_gmail_com")
def lcm_endpoint():
    x = request.args.get("x")
    y = request.args.get("y")

    try:
        x = int(x)
        y = int(y)

        if x < 0 or y < 0:
            return "NaN"

        result = calculate_lcm(x, y)
        return str(result)

    except:
        return "NaN"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)