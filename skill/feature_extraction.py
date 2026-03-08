#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
特征提取工具模块
用于支持维特根斯坦式的深层结构分析
生成时间: 2026-01-22
"""

import re
from typing import Dict, List, Tuple, Any
from collections import Counter


class FeatureExtractor:
    """特征提取器：用于分析文本的深层抽象结构"""

    def __init__(self):
        self.power_keywords = {
            '经济资本': ['钱', '富', '豪', '财', '产', '亿', '万', '投资', '公司', '集团'],
            '社会资本': ['地位', '身份', '权力', '势力', '关系', '人脉', '背景'],
            '文化资本': ['学历', '知识', '技能', '才华', '学术', '研究', '专家'],
            '象征资本': ['名声', '声望', '荣誉', '名气', '威望', '口碑']
        }

        self.emotion_keywords = {
            '压抑': ['忍', '憋', '压抑', '委屈', '无奈', '沉默', '低头'],
            '期待': ['期待', '希望', '等待', '盼望', '渴望'],
            '爆发': ['爆发', '怒', '吼', '喝', '震', '惊'],
            '满足': ['爽', '痛快', '舒畅', '满意', '开心']
        }

    def analyze_power_topology(self, text: str) -> Dict[str, Any]:
        """
        分析权力拓扑结构

        Args:
            text: 待分析文本

        Returns:
            权力拓扑分析结果
        """
        result = {
            '权力货币类型': self._identify_power_currency(text),
            '权力转换点': self._find_power_shift_points(text),
            '拓扑类型推断': self._infer_topology_type(text)
        }
        return result

    def _identify_power_currency(self, text: str) -> List[str]:
        """识别文本中的权力货币类型"""
        currencies = []
        for currency_type, keywords in self.power_keywords.items():
            count = sum(text.count(kw) for kw in keywords)
            if count > 0:
                currencies.append({
                    'type': currency_type,
                    'frequency': count,
                    'density': count / len(text) * 1000  # 每千字出现次数
                })

        # 按频率排序
        currencies.sort(key=lambda x: x['frequency'], reverse=True)
        return currencies

    def _find_power_shift_points(self, text: str) -> List[Dict]:
        """寻找权力转换点（通过关键词识别）"""
        shift_indicators = [
            '原来', '竟然', '没想到', '其实', '真相', '揭露',
            '身份', '实力', '展示', '证明', '震惊', '傻眼'
        ]

        shift_points = []
        for i, indicator in enumerate(shift_indicators):
            positions = [m.start() for m in re.finditer(indicator, text)]
            for pos in positions:
                shift_points.append({
                    'position': pos,
                    'position_percent': round(pos / len(text) * 100, 2),
                    'indicator': indicator,
                    'context': text[max(0, pos-20):min(len(text), pos+20)]
                })

        # 按位置排序
        shift_points.sort(key=lambda x: x['position'])
        return shift_points

    def _infer_topology_type(self, text: str) -> str:
        """推断拓扑类型"""
        # 简单的启发式规则
        hidden_identity_keywords = ['隐藏', '伪装', '低调', '不为人知', '秘密']
        gradual_reveal_keywords = ['逐渐', '慢慢', '一步步', '层层']
        sudden_burst_keywords = ['突然', '瞬间', '爆发', '一下子']

        hidden_count = sum(text.count(kw) for kw in hidden_identity_keywords)
        gradual_count = sum(text.count(kw) for kw in gradual_reveal_keywords)
        sudden_count = sum(text.count(kw) for kw in sudden_burst_keywords)

        if hidden_count > 5:
            if gradual_count > sudden_count:
                return "双层倒置-逐级显现型"
            else:
                return "双层倒置-突然爆发型"
        elif gradual_count > 3:
            return "逐级显现型"
        elif sudden_count > 3:
            return "隐藏-爆发型"
        else:
            return "需要人工判断"

    def analyze_information_architecture(self, text: str) -> Dict[str, Any]:
        """
        分析信息架构

        Args:
            text: 待分析文本

        Returns:
            信息架构分析结果
        """
        result = {
            '视角类型': self._identify_perspective(text),
            '信息释放点': self._find_information_release_points(text),
            '戏剧性讽刺强度': self._calculate_dramatic_irony(text)
        }
        return result

    def _identify_perspective(self, text: str) -> str:
        """识别叙事视角"""
        first_person = len(re.findall(r'[我]', text))
        third_person = len(re.findall(r'[他她它]', text))

        if first_person > third_person * 2:
            return "第一人称（可能限知）"
        elif third_person > first_person * 2:
            return "第三人称（可能全知）"
        else:
            return "混合视角"

    def _find_information_release_points(self, text: str) -> List[Dict]:
        """寻找信息释放点"""
        release_indicators = [
            ('暗示', ['似乎', '好像', '仿佛', '隐约']),
            ('半揭露', ['部分', '一些', '某种程度']),
            ('全揭露', ['原来', '其实', '真相是', '事实上']),
            ('误导', ['以为', '误会', '错觉', '假象'])
        ]

        release_points = []
        for release_type, keywords in release_indicators:
            for keyword in keywords:
                positions = [m.start() for m in re.finditer(keyword, text)]
                for pos in positions:
                    release_points.append({
                        'type': release_type,
                        'position_percent': round(pos / len(text) * 100, 2),
                        'keyword': keyword
                    })

        return sorted(release_points, key=lambda x: x['position_percent'])

    def _calculate_dramatic_irony(self, text: str) -> int:
        """计算戏剧性讽刺强度（0-10）"""
        # 基于读者知道但角色不知道的情况
        irony_indicators = ['不知道', '没发现', '没意识到', '还以为', '竟不知']
        count = sum(text.count(ind) for ind in irony_indicators)

        # 归一化到0-10
        strength = min(10, count)
        return strength

    def analyze_emotional_dynamics(self, text: str) -> Dict[str, Any]:
        """
        分析情感动力学

        Args:
            text: 待分析文本

        Returns:
            情感动力学分析结果
        """
        result = {
            '情绪分布': self._analyze_emotion_distribution(text),
            '情绪曲线类型': self._infer_emotion_curve(text),
            '爽点密度': self._calculate_climax_density(text)
        }
        return result

    def _analyze_emotion_distribution(self, text: str) -> Dict[str, float]:
        """分析情绪分布"""
        distribution = {}
        total_count = 0

        for emotion, keywords in self.emotion_keywords.items():
            count = sum(text.count(kw) for kw in keywords)
            distribution[emotion] = count
            total_count += count

        # 转换为百分比
        if total_count > 0:
            distribution = {k: round(v/total_count*100, 2)
                          for k, v in distribution.items()}

        return distribution

    def _infer_emotion_curve(self, text: str) -> str:
        """推断情绪曲线类型"""
        # 将文本分为4段，分析每段的情绪强度
        segments = [text[i:i+len(text)//4] for i in range(0, len(text), len(text)//4)]

        intensities = []
        for segment in segments[:4]:  # 只取前4段
            positive = sum(segment.count(kw) for kw in ['爽', '痛快', '满意'])
            negative = sum(segment.count(kw) for kw in ['憋', '压抑', '委屈'])
            intensities.append(positive - negative)

        # 判断曲线类型
        if len(intensities) >= 3:
            if intensities[0] < 0 and intensities[-1] > 0:
                if intensities[-1] > intensities[-2] * 2:
                    return "J型（压抑后爆发）"
                else:
                    return "阶梯型（逐步上升）"
            elif all(intensities[i] < intensities[i+1] for i in range(len(intensities)-1)):
                return "线性上升型"
            else:
                return "波浪型（起伏）"

        return "需要更多数据"

    def _calculate_climax_density(self, text: str) -> Dict[str, float]:
        """计算爽点密度"""
        climax_keywords = ['爽', '痛快', '震惊', '傻眼', '跪了', '服了']

        total_climax = sum(text.count(kw) for kw in climax_keywords)

        return {
            'total_count': total_climax,
            'per_1000_chars': round(total_climax / len(text) * 1000, 2),
            'average_interval': round(len(text) / total_climax, 0) if total_climax > 0 else 0
        }

    def extract_abstract_pattern(self, text: str, dna_results: Dict = None) -> Dict[str, Any]:
        """
        提取抽象模式（综合分析）

        Args:
            text: 待分析文本
            dna_results: 其他DNA分析结果（可选）

        Returns:
            抽象模式报告
        """
        pattern = {
            'power_topology': self.analyze_power_topology(text),
            'information_architecture': self.analyze_information_architecture(text),
            'emotional_dynamics': self.analyze_emotional_dynamics(text),
            'abstract_formula': self._generate_abstract_formula(text),
            'innovation_space': self._identify_innovation_space(text, dna_results)
        }

        return pattern

    def _generate_abstract_formula(self, text: str) -> str:
        """生成抽象公式"""
        # 这是一个简化版本，实际应该更复杂
        has_hidden = any(kw in text for kw in ['隐藏', '秘密', '不为人知'])
        has_reveal = any(kw in text for kw in ['揭露', '真相', '原来'])
        has_conflict = any(kw in text for kw in ['冲突', '对抗', '矛盾'])
        has_resolution = any(kw in text for kw in ['解决', '胜利', '成功'])

        formula_parts = []
        if has_hidden:
            formula_parts.append("隐藏状态")
        if has_conflict:
            formula_parts.append("张力累积")
        if has_reveal:
            formula_parts.append("真相揭示")
        if has_resolution:
            formula_parts.append("秩序重建")

        return " → ".join(formula_parts) if formula_parts else "需要人工分析"

    def _identify_innovation_space(self, text: str, dna_results: Dict = None) -> Dict[str, List[str]]:
        """识别创新空间"""
        innovation_space = {
            '可保持的结构': [
                "权力关系的倒置结构",
                "信息不对称的设置",
                "情感曲线的基本形态"
            ],
            '可替换的元素': []
        }

        # 基于权力货币类型提供替换建议
        power_currencies = self._identify_power_currency(text)
        if power_currencies:
            current_type = power_currencies[0]['type']
            alternative_types = [t for t in self.power_keywords.keys() if t != current_type]
            innovation_space['可替换的元素'].append(
                f"权力货币: {current_type} → {'/'.join(alternative_types)}"
            )

        # 添加更多替换建议
        innovation_space['可替换的元素'].extend([
            "具体场景设定（商业/教育/医疗/科研等）",
            "对手角色类型",
            "证明方式（展示/揭露/第三方确认等）"
        ])

        return innovation_space


def create_feature_report(text: str, work_id: str, dna_results: Dict = None) -> str:
    """
    创建特征提取报告

    Args:
        text: 待分析文本
        work_id: 作品ID
        dna_results: 其他DNA分析结果

    Returns:
        Markdown格式的报告
    """
    extractor = FeatureExtractor()
    pattern = extractor.extract_abstract_pattern(text, dna_results)

    report = f"""# 特征提取分析报告

## 作品基本信息
- 作品ID: {work_id}
- 分析时间: {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- 分析版本: v1
- 文本长度: {len(text)} 字

---

## 一、核心抽象模式

### 模式公式
```
{pattern['abstract_formula']}
```

---

## 二、五维特征矩阵

### 2.1 权力拓扑分析

**拓扑类型**: {pattern['power_topology']['拓扑类型推断']}

**权力货币分布**:
"""

    for currency in pattern['power_topology']['权力货币类型']:
        report += f"\n- {currency['type']}: 出现{currency['frequency']}次 (密度: {currency['density']:.2f}/千字)"

    report += f"""

**权力转换点** (共{len(pattern['power_topology']['权力转换点'])}个):
"""

    for i, point in enumerate(pattern['power_topology']['权力转换点'][:5], 1):  # 只显示前5个
        report += f"\n{i}. 位置{point['position_percent']}% - 标志词: {point['indicator']}"

    report += f"""

### 2.2 信息架构分析

**视角类型**: {pattern['information_architecture']['视角类型']}

**戏剧性讽刺强度**: {pattern['information_architecture']['戏剧性讽刺强度']}/10

**信息释放节奏**:
"""

    release_points = pattern['information_architecture']['信息释放点']
    for release_type in ['暗示', '半揭露', '全揭露', '误导']:
        type_points = [p for p in release_points if p['type'] == release_type]
        if type_points:
            report += f"\n- {release_type}: {len(type_points)}次"

    report += f"""

### 2.3 情感动力学分析

**情绪曲线类型**: {pattern['emotional_dynamics']['情绪曲线类型']}

**情绪分布**:
"""

    for emotion, percentage in pattern['emotional_dynamics']['情绪分布'].items():
        report += f"\n- {emotion}: {percentage}%"

    climax = pattern['emotional_dynamics']['爽点密度']
    report += f"""

**爽点密度**:
- 总计: {climax['total_count']}个
- 密度: {climax['per_1000_chars']}/千字
- 平均间隔: {climax['average_interval']}字

---

## 三、创新空间地图

### 3.1 可保持的结构特征
"""

    for structure in pattern['innovation_space']['可保持的结构']:
        report += f"\n- {structure}"

    report += "\n\n### 3.2 可替换的具体元素\n"

    for element in pattern['innovation_space']['可替换的元素']:
        report += f"\n- {element}"

    report += """

---

## 四、创作指导建议

### 4.1 结构层面（必须遵守）
- 保持权力关系的基本拓扑结构
- 维持信息不对称的设置逻辑
- 遵循情感曲线的基本形态

### 4.2 内容层面（可以创新）
- 更换权力货币的具体形式
- 替换场景设定和行业背景
- 创新对手角色的具体特征
- 设计新的证明/揭露方式

### 4.3 风险提示
⚠️ 避免破坏核心的权力倒置结构
⚠️ 保持信息释放的节奏感
⚠️ 确保情感爆发点的设置合理

---

## 五、质量检查清单

- [ ] 权力拓扑是否清晰？
- [ ] 信息不对称是否建立？
- [ ] 情感曲线是否有效？
- [ ] 创新空间是否明确？
- [ ] 可复用性是否强？

---

*本报告由特征提取分析器v1自动生成*
*理论基础: 维特根斯坦、福柯、拉康、德勒兹、巴赫金*
"""

    return report


if __name__ == "__main__":
    # 测试代码
    sample_text = """
    他隐藏了自己的真实身份，在公司里默默工作。
    同事们都以为他只是个普通员工，经常轻视他。
    但其实，他才是这家公司真正的老板。
    当真相揭露的那一刻，所有人都震惊了。
    """

    extractor = FeatureExtractor()
    result = extractor.extract_abstract_pattern(sample_text)

    print("=== 特征提取测试 ===")
    print(f"拓扑类型: {result['power_topology']['拓扑类型推断']}")
    print(f"抽象公式: {result['abstract_formula']}")
    print(f"情绪曲线: {result['emotional_dynamics']['情绪曲线类型']}")
