#reformat date from holidays dataset for mvc dataset
def swap_date(date):
  dates = date.split("/")
  return f"{dates[1]}/{dates[2]}/{dates[0]}"

#make sure there is no factor that is in contributing factor vehicle 2, but not in contributing factor vehicle 1
def compare_factors(df_mvc_holiday_day_only):
  return len(list(set(list(df_mvc_holiday_day_only["contributing_factor_vehicle_2"].unique())) - set(list(df_mvc_holiday_day_only["contributing_factor_vehicle_1"].unique()))))

#setup the heatmap for the amount of collisions based on holiday name and contributing factor vehicle 1
def get_heat_map_holiday(df_mvc_holiday_day_only):
  contributing_factors = df_mvc_holiday_day_only["contributing_factor_vehicle_1"].unique()
  holidays = df_mvc_holiday_day_only["holiday_name"].unique()

  heat_map_num = [[0] * len(holidays) for _ in range(len(contributing_factors))]

  for index1, contributing_factor in enumerate(contributing_factors):
    for index2, holiday in enumerate(holidays):
      rows_count =  df_mvc_holiday_day_only[(df_mvc_holiday_day_only["contributing_factor_vehicle_1"] == contributing_factor) & (df_mvc_holiday_day_only["holiday_name"] == holiday)].shape[0]
      heat_map_num[index1][index2] += rows_count

  return heat_map_num

