from unittest.mock import MagicMock


def test_mock_vertex_generative_model():

    mock_model = MagicMock()

    mock_model.generate_content.return_value = \
        "autoscaling load balancing"

    response = mock_model.generate_content(
        "peak load"
    )

    assert "autoscaling" in response