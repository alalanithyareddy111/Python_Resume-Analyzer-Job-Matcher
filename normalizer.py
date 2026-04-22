def normalize_text(text):
    text=text.lower()

    replacements={
        ".net": "dotnet",
        "asp.net": "aspdotnet",
        "asp.net core": "aspdotnetcore",
        "react.js":"react",
        "reactjs":"react",
        "node.js":"node",
        "nodejs":"node",
        "restful api":"rest api"
    }
    for old,new in replacements.items():
        text=text.replace(old,new)
    return text


DISPLAY_NAMES = {

    "dotnet": ".NET",
    "react": "React",
    "node": "Node.js",
    "rest api": "REST API",
    "aspdotnet": "ASP.NET",
    "aspdotnetcore": "ASP.NET Core"
}