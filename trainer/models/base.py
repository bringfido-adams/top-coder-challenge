# This file defines the standard interface for all reimbursement models.
# Each model should be a separate Python file within this 'models' directory.
# A model file must implement the following two functions:

def get_config():
    """
    Returns a dictionary of the model's tunable parameters and their default values.

    The keys of the dictionary are the parameter names (e.g., 'per_diem_rate'),
    and the values are the default settings for those parameters.

    This function allows the model_tuner to discover the parameters
    of a model and provides a baseline configuration.

    :return: A dictionary of model parameters.
    :rtype: dict
    """
    # Example implementation:
    # return {
    #     'per_diem_short': 100,
    #     'mileage_rate_medium': 0.58,
    #     # ... other parameters
    # }
    raise NotImplementedError("This function must be implemented by the model.")


def calculate_reimbursement(days, miles, receipts, config):
    """
    Calculates the reimbursement amount based on a given configuration.

    This is the core logic of the model. It takes the trip inputs and a
    configuration dictionary (which has the same structure as the one
    returned by get_config()) and returns the calculated reimbursement amount.

    :param int days: The number of days for the trip.
    :param int miles: The number of miles traveled.
    :param float receipts: The total amount of receipts.
    :param dict config: A dictionary of parameters to control the calculation.

    :return: The calculated reimbursement amount.
    :rtype: float
    """
    raise NotImplementedError("This function must be implemented by the model.")
