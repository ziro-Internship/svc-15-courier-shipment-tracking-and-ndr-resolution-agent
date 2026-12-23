from app.tools import get_ndr_list


def ndr_node(state: dict) -> dict:
    """Handle NDR follow-up requests."""

    result = get_ndr_list.invoke({})

    return {
        **state,
        "response": result
    }from app.tools import get_ndr_list


def ndr_node(state: dict) -> dict:
    """Handle NDR follow-up requests."""

    result = get_ndr_list.invoke({})

    return {
        **state,
        "response": result
    }from app.tools import get_ndr_list


def ndr_node(state: dict) -> dict:
    """Handle NDR follow-up requests."""

    result = get_ndr_list.invoke({})

    return {
        **state,
        "response": result
    }