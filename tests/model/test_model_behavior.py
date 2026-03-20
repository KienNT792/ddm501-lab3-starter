"""
Model behavioral tests.

These tests verify the model's behavior patterns:
- Invariance: Output shouldn't change for certain perturbations
- Directional: Output should change in expected direction
- Minimum Functionality: Basic cases the model must handle

Run tests:
    pytest tests/model/test_model_behavior.py -v
"""

import pytest


class TestModelInvariance:
    """
    Invariance tests - output shouldn't change for certain perturbations.

    These tests ensure that the model produces consistent results
    when given the same inputs.
    """

    # =========================================================================
    # Deterministic Output Tests
    # =========================================================================

    def test_same_input_same_output(self, trained_model):
        """Test that same input always produces same output."""
        result1 = trained_model.predict("196", "242")
        result2 = trained_model.predict("196", "242")
        assert result1 == result2

    def test_multiple_calls_consistent(self, trained_model):
        """Test that multiple calls produce consistent results."""
        results = [trained_model.predict("196", "242") for _ in range(5)]
        assert all(r == results[0] for r in results)

    # =========================================================================
    # Batch Order Invariance Tests
    # =========================================================================

    def test_batch_order_independent(self, trained_model):
        """Test that batch predictions are independent of input order."""
        pairs1 = [("196", "242"), ("186", "302")]
        pairs2 = [("186", "302"), ("196", "242")]

        results1 = trained_model.predict_batch(pairs1)
        results2 = trained_model.predict_batch(pairs2)

        # Results for same pairs should be equal regardless of order
        assert results1[0] == results2[1]  # ("196", "242")
        assert results1[1] == results2[0]  # ("186", "302")

    def test_individual_vs_batch_same_results(self, trained_model):
        """Test that individual and batch predictions match."""
        pairs = [("196", "242"), ("186", "302"), ("22", "377")]

        # Individual predictions
        individual_results = [
            trained_model.predict(uid, mid) for uid, mid in pairs
        ]

        # Batch predictions
        batch_results = trained_model.predict_batch(pairs)

        assert individual_results == batch_results


class TestModelDirectional:
    """
    Directional tests - output should change in expected direction.

    These tests verify that the model behaves sensibly when inputs
    change in predictable ways.
    """

    # =========================================================================
    # Directional Tests
    # =========================================================================

    def test_predictions_are_reasonable(self, trained_model, known_user_movie_pairs):
        """Test that predictions are reasonably close to actual ratings."""
        for pair in known_user_movie_pairs:
            prediction = trained_model.predict(pair["user_id"], pair["movie_id"])
            actual = pair["actual_rating"]
            assert abs(prediction - actual) < 1.5, (
                f"Prediction {prediction} too far from actual {actual} "
                f"for user={pair['user_id']}, movie={pair['movie_id']}"
            )

    def test_different_movies_different_predictions(self, trained_model):
        """Test that different movies can get different predictions."""
        pred1 = trained_model.predict("196", "242")
        pred2 = trained_model.predict("196", "302")
        pred3 = trained_model.predict("196", "377")

        predictions = {pred1, pred2, pred3}
        # At least 2 different predictions for 3 different movies
        assert len(predictions) >= 2, "All predictions for different movies are identical"

    def test_different_users_different_predictions(self, trained_model):
        """Test that different users can get different predictions."""
        pred1 = trained_model.predict("196", "242")
        pred2 = trained_model.predict("186", "242")
        pred3 = trained_model.predict("22", "242")

        predictions = {pred1, pred2, pred3}
        # At least 2 different predictions for 3 different users
        assert len(predictions) >= 2, "All predictions for different users are identical"


class TestMinimumFunctionality:
    """
    Minimum functionality tests - basic cases the model must handle.

    These are simple test cases that the model absolutely must pass
    to be considered functional.
    """

    # =========================================================================
    # Minimum Functionality Tests
    # =========================================================================

    def test_can_predict_for_known_user(self, trained_model):
        """Test that model can make prediction for known user."""
        prediction = trained_model.predict("196", "242")
        assert prediction is not None
        assert 1.0 <= prediction <= 5.0

    def test_can_predict_for_multiple_users(self, trained_model, known_user_movie_pairs):
        """Test that model can make predictions for multiple known users."""
        for pair in known_user_movie_pairs:
            prediction = trained_model.predict(pair["user_id"], pair["movie_id"])
            assert prediction is not None
            assert 1.0 <= prediction <= 5.0

    def test_predictions_not_all_same(self, trained_model, known_user_movie_pairs):
        """Test that not all predictions are the same value."""
        predictions = [
            trained_model.predict(p["user_id"], p["movie_id"])
            for p in known_user_movie_pairs
        ]
        assert len(set(predictions)) > 1, "All predictions are identical"

    # =========================================================================
    # Edge Case Tests
    # =========================================================================

    def test_handles_unknown_user_gracefully(self, trained_model, unknown_users):
        """Test that model handles unknown users without crashing."""
        for user_id in unknown_users:
            try:
                prediction = trained_model.predict(user_id, "242")
                # If it returns, should be valid
                assert 1.0 <= prediction <= 5.0
            except (ValueError, KeyError):
                pass  # Acceptable to raise error

    def test_handles_unknown_movie_gracefully(self, trained_model, unknown_movies):
        """Test that model handles unknown movies without crashing."""
        for movie_id in unknown_movies:
            try:
                prediction = trained_model.predict("196", movie_id)
                # If it returns, should be valid
                assert 1.0 <= prediction <= 5.0
            except (ValueError, KeyError):
                pass  # Acceptable to raise error


class TestModelPerformance:
    """
    Performance-related behavioral tests.

    These tests verify that the model performs adequately
    on known test cases.
    """

    # =========================================================================
    # Performance Tests (BONUS)
    # =========================================================================

    def test_average_error_acceptable(self, trained_model, known_user_movie_pairs):
        """Test that average prediction error is acceptable (MAE < 1.0)."""
        errors = []
        for pair in known_user_movie_pairs:
            prediction = trained_model.predict(pair["user_id"], pair["movie_id"])
            actual = pair["actual_rating"]
            errors.append(abs(prediction - actual))

        mae = sum(errors) / len(errors)
        assert mae < 1.0, f"Mean absolute error {mae:.4f} is too high"

    def test_no_extreme_errors(self, trained_model, known_user_movie_pairs):
        """Test that there are no extreme prediction errors (max error < 3.0)."""
        for pair in known_user_movie_pairs:
            prediction = trained_model.predict(pair["user_id"], pair["movie_id"])
            actual = pair["actual_rating"]
            error = abs(prediction - actual)
            assert error < 3.0, (
                f"Extreme error {error:.2f} for user={pair['user_id']}, "
                f"movie={pair['movie_id']}"
            )


class TestModelRobustness:
    """Robustness tests - model behavior under unusual conditions."""

    # =========================================================================
    # Robustness Tests (BONUS)
    # =========================================================================

    def test_handles_string_numeric_ids(self, trained_model):
        """Test that model handles string IDs that look like numbers."""
        prediction = trained_model.predict("196", "242")
        assert isinstance(prediction, float)
        assert 1.0 <= prediction <= 5.0

    def test_handles_leading_zeros_in_ids(self, trained_model):
        """Test that model handles IDs with leading zeros."""
        # "001" vs "1" might be treated differently by the model
        try:
            pred_with_zeros = trained_model.predict("001", "001")
            assert 1.0 <= pred_with_zeros <= 5.0
        except (ValueError, KeyError):
            pass  # Acceptable if model doesn't recognize these


# =============================================================================
# Run tests
# =============================================================================
if __name__ == "__main__":
    pytest.main([__file__, "-v"])
