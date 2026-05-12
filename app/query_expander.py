class MockGenerativeModel:
    """
    Mock version of Vertex AI GenerativeModel
    """

    def generate_content(self, query):

        expansions = {

            "How does the system handle peak load?":
                """
                Explain autoscaling, Kubernetes HPA,
                traffic spikes, horizontal scaling,
                load balancing, distributed systems,
                infrastructure scalability
                """,

            "How is downtime prevented?":
                """
                Explain redundancy, failover systems,
                disaster recovery, active-active replication,
                fault tolerance
                """,

            "How are requests routed efficiently?":
                """
                Explain API gateway, routing,
                traffic distribution, load balancers,
                request management
                """
        }

        return expansions.get(query, query)


class QueryExpander:

    def __init__(self):
        self.model = MockGenerativeModel()

    def expand_query(self, query):

        expanded_query = self.model.generate_content(query)

        return expanded_query.strip()