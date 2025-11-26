# 한글 폰트 설치 (Colab)
!apt-get -qq install fonts-nanum > /dev/null 2>&1
!fc-cache -fv > /dev/null 2>&1  # 폰트 캐시 갱신

import numpy as np
import matplotlib.pyplot as plt
import re
from sympy import symbols, sympify, factor, diff, integrate
import mplcursors

# 한글 폰트 설정
plt.rc('font', family='NanumGothic')
plt.rcParams['axes.unicode_minus'] = False
%matplotlib inline

# --- 함수 전처리 ---
def preprocess_func(func_str):
    func_str = func_str.replace('^', '**')
    func_str = re.sub(r'(\d)(x)', r'\1*\2', func_str)
    func_str = re.sub(r'(x)(\d)', r'\1*\2', func_str)
    return func_str

# --- 사용자 입력 ---
func_input = input("함수 입력 (예: x^2 + 5x + 6): ")
func_processed = preprocess_func(func_input)

# --- SymPy 설정 ---
x_sym = symbols('x')
expr = sympify(func_processed)
factored_expr = factor(expr)
diff_expr = diff(expr, x_sym)
int_expr = integrate(expr, x_sym)

print(f"입력 함수: {func_input}")
print(f"인수분해 결과: {factored_expr}")
print(f"미분: {diff_expr}")
print(f"적분: {int_expr} + C")

# --- x 범위 설정 ---
x_vals = np.linspace(-10, 10, 400)

# --- 안전한 eval 환경 ---
allowed_funcs = {
    'sin': np.sin, 'cos': np.cos, 'tan': np.tan,
    'exp': np.exp, 'log': np.log, 'sqrt': np.sqrt, 'abs': np.abs
}
safe_dict = allowed_funcs.copy()
safe_dict['x'] = x_vals

# --- y 값 계산 ---
y_orig = eval(func_processed, {"__builtins__": None}, safe_dict)                  # 원 함수
y_fact = np.array([float(factored_expr.subs(x_sym, val)) for val in x_vals])     # 인수분해
y_diff = np.array([float(diff_expr.subs(x_sym, val)) for val in x_vals])         # 미분
y_int = np.array([float(int_expr.subs(x_sym, val)) for val in x_vals])           # 적분

# --- 그래프 그리기 ---
fig, ax = plt.subplots(figsize=(10,6))
ax.plot(x_vals, y_orig, label=f'원 함수: {func_input}', color='blue')
ax.plot(x_vals, y_fact, label=f'인수분해: {factored_expr}', color='green', linestyle='--')
ax.plot(x_vals, y_diff, label=f'미분: {diff_expr}', color='red', linestyle='-.')
ax.plot(x_vals, y_int, label=f'적분: {int_expr} + C', color='purple', linestyle=':')

ax.set_title('함수 그래프 및 인수분해/미분/적분', fontsize=14)
ax.set_xlabel('x', fontsize=12)
ax.set_ylabel('y', fontsize=12)
ax.grid(True)
ax.legend(fontsize=10)

# --- 클릭 좌표 표시 ---
cursor = mplcursors.cursor(ax, hover=False)
clicked_points = []

@cursor.connect("add")
def on_add(sel):
    x_click, y_click = sel.target
    print(f'클릭 좌표: x={x_click:.3f}, y={y_click:.3f}')
    clicked_points.append((x_click, y_click))

import warnings
import matplotlib.pyplot as plt

# matplotlib 경고 무시
warnings.filterwarnings("ignore", category=UserWarning, module="matplotlib")

# 한글 폰트 대신 기본 폰트 사용
plt.rcParams['axes.unicode_minus'] = False

# 예제 그래프
x = range(-10, 11)
y = [i**2 + 2*i + 1 for i in x]
plt.plot(x, y, label="f(x)=x^2+2x+1")
plt.title("함수 그래프")
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.show()

import warnings
warnings.filterwarnings("ignore", category=UserWarning)
warnings.filterwarnings("ignore", category=RuntimeWarning)
import warnings
warnings.filterwarnings("ignore", category=UserWarning)
