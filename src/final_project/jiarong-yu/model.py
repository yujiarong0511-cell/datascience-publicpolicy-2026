import statsmodels.formula.api as smf

def baseline_model(afro_godad_boundary_aggregate_FINAL):
    model = smf.ols(data=afro_godad_boundary_aggregate_FINAL,
                    formula='q81e~CHN_num*WB_num + CHN_num*WB_num_binary').fit()
    print("------------Baseline------------")
    print(model.summary())
    print("--------------------------------")

def robustness_check(afro_godad_boundary_aggregate_FINAL):
    # Replace X: CHN_num → CHN_amount
    model_1 = smf.ols(data=afro_godad_boundary_aggregate_FINAL,
                      formula='q81e~CHN_amount*WB_num + CHN_amount*WB_num_binary').fit()
    print("------------Robustness Check 1: Replace X------------")
    print(model_1.summary())
    print("-----------------------------------------------------")
    
    # Replace M: WB_num → WB_amount
    model_2 = smf.ols(data=afro_godad_boundary_aggregate_FINAL,
                      formula='q81e~CHN_num*WB_amount + CHN_num*WB_num_binary').fit()
    print("------------Robustness Check 2: Replace M------------")
    print(model_2.summary())
    print("-----------------------------------------------------")
    
    # Replace Y: q81e → q81b
    model_3 = smf.ols(data=afro_godad_boundary_aggregate_FINAL,
                      formula='q81b~CHN_num*WB_num + CHN_num*WB_num_binary').fit()
    print("------------Robustness Check 3: Replace Y------------")
    print(model_3.summary())
    print("-----------------------------------------------------")

def run(afro_godad_boundary_aggregate_FINAL):
    baseline_model(afro_godad_boundary_aggregate_FINAL)
    robustness_check(afro_godad_boundary_aggregate_FINAL)