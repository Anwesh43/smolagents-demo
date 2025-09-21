from smolagents import CodeAgent


class AgentBuilder:
    def __init__(self):
        self.tools = []
        # self.model = InferenceClientModel()
        # self.tools = [WebSearchTool(), WikipediaSearchTool()]

    def setModel(self, model):
        self.model = model
        return self

    def addTool(self, tool):
        self.tools.append(tool)
        return self

    def build(self):
        self.agent = CodeAgent(model=self.model, tools=self.tools)

    def run(self, prompt):
        return self.agent.run(prompt)
