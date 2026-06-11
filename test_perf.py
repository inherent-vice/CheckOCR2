import pandas as pd
import time
from checkocr2.excel_io import resolve_columns, CODE_COL, NAME_COL, _excel_cell_text, empty_row

def load_grid_rows_orig(df, col_map):
    rows = []
    for _, source_row in df.iterrows():
        row = empty_row()
        code_col = col_map.get(CODE_COL)
        name_col = col_map.get(NAME_COL)
        if code_col and code_col in source_row:
            row[CODE_COL] = _excel_cell_text(source_row[code_col])
        if name_col and name_col in source_row:
            row[NAME_COL] = _excel_cell_text(source_row[name_col])
        rows.append(row)
    return rows

def load_grid_rows_opt(df, col_map):
    rows = []
    code_col = col_map.get(CODE_COL)
    name_col = col_map.get(NAME_COL)
    records = df.to_dict('records')
    for source_row in records:
        row = empty_row()
        if code_col and code_col in source_row:
            row[CODE_COL] = _excel_cell_text(source_row[code_col])
        if name_col and name_col in source_row:
            row[NAME_COL] = _excel_cell_text(source_row[name_col])
        rows.append(row)
    return rows

df = pd.DataFrame({
    'code': ['A' + str(i) for i in range(10000)],
    'name': ['Name ' + str(i) for i in range(10000)],
})
col_map, _ = resolve_columns(list(df.columns))

t0 = time.time()
r1 = load_grid_rows_orig(df, col_map)
t1 = time.time()

t2 = time.time()
r2 = load_grid_rows_opt(df, col_map)
t3 = time.time()

print(f"Original: {t1-t0:.4f}s")
print(f"Optimized: {t3-t2:.4f}s")
print(f"Equal? {r1 == r2}")
