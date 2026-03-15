from graphviz import Digraph

dot = Digraph(comment='Experiment Design', format='png')
dot.attr(rankdir='TB')          # 从上到下布局

# 节点定义
dot.node('A', '种植模式')
dot.node('B', '接种AMF')
dot.node('C', '未接种AMF')

dot.node('D', '单作')
dot.node('E', '间作')

dot.node('F', 'AM-G')
dot.node('G', 'AM-P')
dot.node('H', 'AM-M')

dot.node('I', 'NAM-G')
dot.node('J', 'NAM-P')
dot.node('K', 'NAM-M')

# 连接关系
dot.edge('A', 'B')
dot.edge('A', 'C')

dot.edge('B', 'D')
dot.edge('B', 'E')

dot.edge('C', 'D')
dot.edge('C', 'E')

# 补上缺失的 AM-P 和 NAM-P（假设单作才有 P 处理）
dot.edge('D', 'F')   # 单作 → AM-G
dot.edge('D', 'G')   # 单作 → AM-P
dot.edge('D', 'I')   # 单作 → NAM-G
dot.edge('D', 'J')   # 单作 → NAM-P

# 间作只有 M 处理（保持你原来的设计）
dot.edge('E', 'H')   # 间作 → AM-M
dot.edge('E', 'K')   # 间作 → NAM-M

# 美化设置（中文显示更友好）
dot.attr('node', shape='box', style='filled', fillcolor='lightyellow', fontname='Microsoft YaHei, SimHei, Arial')
dot.attr('edge', arrowsize='0.9', color='navy')

# 强制同一层级对齐（让图更整齐）
with dot.subgraph() as s:
    s.attr(rank='same')
    s.node('B')
    s.node('C')

with dot.subgraph() as s:
    s.attr(rank='same')
    s.node('D')
    s.node('E')

with dot.subgraph() as s:
    s.attr(rank='same')
    s.node('F')
    s.node('G')
    s.node('I')
    s.node('J')

with dot.subgraph() as s:
    s.attr(rank='same')
    s.node('H')
    s.node('K')

# 生成文件（取消 view=True 避免本地弹窗）
dot.render('experiment_design', format='png', cleanup=True)
# 如果你想要直接在 Jupyter 显示，可以用：
# from IPython.display import Image
# Image(dot.render(format='png'))
