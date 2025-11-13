# imports
import requests
from bs4 import BeautifulSoup
import matplotlib.pyplot as plt


# ------------------------ Helper functions --------------------------
def take_raw_html_from_URL(url):
    try:
        request = requests.get(url)
        request.encoding = request.apparent_encoding
        data = request.text
    except:
        print("Url cannot be reached.")
        return
    return data


def unicode_data_extractor(token):

    ENCODER_1 = "\u2588"  # For full-rectangle
    ENCODER_2 = "\u2591"  # For grey-rectangle

    temp_str = str(token.string)
    # check if is coordinate
    if temp_str.isdigit():
        return int(temp_str)
    # check if is encoded
    elif temp_str == ENCODER_1 or temp_str == ENCODER_2:
        return temp_str
    else:
        return None


def grid_dimension_limits(object_container):
    x, y = 0, 0
    cont_len = len(object_container)

    for elem in range(cont_len):
        x = max(x, object_container[elem][1][0])
        y = max(y, object_container[elem][1][1])

    return (x, y)


def plot_builder(grid_dims, data):
    data_len = len(data)
    p_unicode = ""  # Points to unicode object per iteration of list

    fig, ax = plt.subplots()
    plt.tick_params(bottom=False, left=False)

    ax.set(xlim=(0, grid_dims[0] * 3), ylim=(0, grid_dims[1] * 5))
    ax.set_xticklabels([])
    ax.set_yticklabels([])

    for item in range(data_len):
        x_cord = data[item][1][0]
        y_cord = data[item][1][1]
        p_unicode = data[item][0]
        plt.text(x_cord, y_cord, p_unicode, fontsize=12)

    plt.grid()
    plt.show()


# ------------------------ main function --------------------------
def google_doc_decoder(url):
    temp_list = []
    num_list = []
    unicode_input_data = []
    # takes raw_html from url
    data = take_raw_html_from_URL(url)

    # Parses HTML tag <span> to locate unicode data
    soup = BeautifulSoup(data, "html.parser")
    tokens = soup.find_all("span")

    for elem in tokens:
        temp_var = unicode_data_extractor(elem)

        if temp_var is None:
            continue

        if len(temp_list) == 2:
            unicode_input_data.append(temp_list)
            temp_list = []

        if not isinstance(temp_var, int):
            temp_list.append(temp_var)
            continue

        num_list.append(temp_var)

        if len(num_list) == 2:
            temp_list.append(tuple(num_list))
            num_list = []

    # display a graphinc of correctly oriented letters.
    plot_builder(
        grid_dimension_limits(unicode_input_data),
        unicode_input_data,
    )


if __name__ == "__main__":
    url_input = input(
        "Insert a valid URL"
    )  # "https://docs.google.com/document/d/e/2PACX-1vRPzbNQcx5UriHSbZ-9vmsTow_R6RRe7eyAU60xIF9Dlz-vaHiHNO2TKgDi7jy4ZpTpNqM7EvEcfr_p/pub"
    url_string = str(url_input)
    results = google_doc_decoder(url_string)
