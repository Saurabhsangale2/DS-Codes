class BullyAlgorithm:

    def __init__(self, nodeId, nodes):
        self.nodeId = nodeId
        self.nodes = nodes

    def startElection(self):
        highestNodeId = self.nodeId

        # Send "Election" messages to higher ID nodes
        for i in range(self.nodeId + 1, max(self.nodes) + 1):
            if i in self.nodes:
                print(f"Node {self.nodeId} sends Election message to Node {i}")

        # Wait for "OK" messages
        for i in range(self.nodeId + 1, max(self.nodes) + 1):
            if i in self.nodes:
                print(f"Node {self.nodeId} waiting for OK message from Node {i}")

        # Assume higher nodes respond
        for i in range(self.nodeId + 1, max(self.nodes) + 1):
            if i in self.nodes:
                print(f"Node {self.nodeId} received OK message from Node {i}")
                highestNodeId = i

        # Decide coordinator
        if highestNodeId != self.nodeId:
            print(f"Node {self.nodeId} sends Coordinator message to Node {highestNodeId}")
        else:
            print(f"Node {self.nodeId} is the new coordinator")


# Create a list of node IDs
nodes = [1, 2, 3, 4, 5]

# Create instance
bully = BullyAlgorithm(3, nodes)

# Start election
bully.startElection()