from calculate_button_combination_results import buttons_list,test_buttons_list,apply_single_button


def assemble_reachables_list(buttons):
    reachables_list = []
    open_totals = [0]
    while True:
        this_round_results = []
        for t in open_totals:
            for b in buttons:
                result = apply_single_button(t,b)
                if result <= 9999 and result != t:
                    if not result in reachables_list: this_round_results.append(result)
        if [*set(reachables_list+open_totals)] == reachables_list: return reachables_list
        reachables_list = [*set(reachables_list+open_totals)]
        open_totals = [*set([*this_round_results])]


result = assemble_reachables_list(buttons_list)
print(result)
print(sum(result))