from app.query_expander import QueryExpander


def test_query_expansion():

    expander = QueryExpander()

    expanded_query = expander.expand_query(
        "How does the system handle peak load?"
    )

    assert "autoscaling" in expanded_query