#!/usr/bin/env python3
"""
Predictive Governance Advisory System
Author: Pranay M.

AI that models potential outcomes of policy decisions across multiple
time horizons and impact dimensions.
"""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown
from rich.prompt import Prompt
import json
import sys

console = Console()

BANNER = """
╔═══════════════════════════════════════════════════════════════════════════════╗
║            🏛️ PREDICTIVE GOVERNANCE ADVISORY SYSTEM 🏛️                        ║
║                    Multi-Horizon Policy Outcome Modeling                       ║
║                           Author: Pranay M.                                    ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

MODULES = {
    "1": ("Policy Analyzer", "policy", "Analyze policy proposals"),
    "2": ("Outcome Modeler", "outcome", "Model policy outcomes"),
    "3": ("Time Horizon Planner", "horizon", "Plan across time horizons"),
    "4": ("Stakeholder Impact Assessor", "stakeholder", "Assess stakeholder impacts"),
    "5": ("Unintended Consequence Detector", "unintended", "Detect unintended consequences"),
    "6": ("Trade-off Optimizer", "tradeoff", "Optimize policy trade-offs"),
    "7": ("Implementation Simulator", "implementation", "Simulate implementation"),
    "8": ("Feedback Loop Analyzer", "feedback", "Analyze policy feedback loops"),
    "9": ("Scenario Comparator", "scenario", "Compare policy scenarios"),
    "10": ("Governance Dashboard", "dashboard", "View governance advisory dashboard")
}

SYSTEM_PROMPTS = {
    "policy": """You are an expert policy analyst and governance advisor.

For each policy analysis, examine:

1. **Policy Description**: What the policy does
2. **Objectives**: Stated and implied goals
3. **Mechanisms**: How policy achieves goals
4. **Scope**: Who and what is affected
5. **Legal/Constitutional Fit**: Compatibility with framework
6. **Political Feasibility**: Likelihood of implementation

Analyze policy proposals comprehensively.""",

    "outcome": """You are an expert in policy outcome modeling and prediction.

For each outcome model, predict:

1. **Primary Outcomes**: Direct intended effects
2. **Secondary Outcomes**: Indirect effects
3. **Behavioral Responses**: How people will adapt
4. **Economic Impacts**: Financial effects
5. **Social Impacts**: Community effects
6. **Confidence Assessment**: Certainty in predictions

Model potential policy outcomes.""",

    "horizon": """You are an expert in long-term policy planning.

For each time horizon analysis, plan:

1. **Short-term (0-2 years)**: Immediate effects
2. **Medium-term (2-10 years)**: Developing impacts
3. **Long-term (10-30 years)**: Extended consequences
4. **Generational (30+ years)**: Legacy effects
5. **Milestone Markers**: Key decision points
6. **Adaptation Needs**: How to adjust over time

Plan across multiple time horizons.""",

    "stakeholder": """You are an expert in stakeholder impact assessment.

For each stakeholder assessment, evaluate:

1. **Stakeholder Identification**: Who is affected
2. **Impact Distribution**: How effects are distributed
3. **Vulnerability Analysis**: Who is most vulnerable
4. **Benefit Distribution**: Who gains
5. **Burden Distribution**: Who bears costs
6. **Equity Assessment**: Fairness of distribution

Assess impacts on all stakeholders.""",

    "unintended": """You are an expert in systemic effects and unintended consequences.

For each unintended consequence detection, identify:

1. **Perverse Incentives**: Behaviors contrary to intent
2. **System Gaming**: How policy might be exploited
3. **Cascade Effects**: Ripple effects through systems
4. **Interaction Effects**: Conflicts with other policies
5. **Adaptation Responses**: How system adapts
6. **Mitigation Strategies**: Preventing bad outcomes

Detect potential unintended consequences.""",

    "tradeoff": """You are an expert in policy optimization and trade-offs.

For each trade-off optimization, analyze:

1. **Trade-off Identification**: What's being traded
2. **Value Weighting**: Relative importance
3. **Optimization Approach**: How to balance
4. **Pareto Analysis**: Win-win possibilities
5. **Compensation Mechanisms**: Offsetting losses
6. **Optimal Configuration**: Recommended balance

Optimize policy trade-offs.""",

    "implementation": """You are an expert in policy implementation and execution.

For each implementation simulation, model:

1. **Implementation Pathway**: How to roll out
2. **Resource Requirements**: What's needed
3. **Capacity Assessment**: Can it be done?
4. **Barrier Analysis**: What might block success
5. **Compliance Prediction**: Will it be followed?
6. **Success Factors**: What enables success

Simulate policy implementation.""",

    "feedback": """You are an expert in systems dynamics and feedback loops.

For each feedback loop analysis, identify:

1. **Reinforcing Loops**: Self-amplifying cycles
2. **Balancing Loops**: Self-correcting cycles
3. **Delay Effects**: Time lags in system
4. **Tipping Points**: Critical thresholds
5. **System Stability**: Equilibrium analysis
6. **Intervention Points**: Where to influence

Analyze policy feedback loops.""",

    "scenario": """You are an expert in scenario analysis and policy comparison.

For each scenario comparison, develop:

1. **Scenario Definitions**: Alternative policy paths
2. **Outcome Projections**: Results by scenario
3. **Risk Comparison**: Risks by scenario
4. **Resource Comparison**: Costs by scenario
5. **Flexibility Assessment**: Adaptability by scenario
6. **Recommendation**: Preferred approach

Compare policy scenarios comprehensively.""",

    "dashboard": """You are an expert in governance analytics and advising.

For each dashboard, generate:

1. **Policy Portfolio**: Active policies analyzed
2. **Outcome Projections**: Predicted effects
3. **Risk Indicators**: Warning signals
4. **Stakeholder Status**: Impact distribution
5. **Implementation Progress**: Execution status
6. **Advisory Priorities**: Key recommendations

View governance advisory dashboard."""
}

def get_multiline_input(prompt_text):
    console.print(f"\n[cyan]{prompt_text}[/cyan]")
    console.print("[dim](Type 'END' on a new line when finished)[/dim]\n")
    lines = []
    while True:
        try:
            line = input()
            if line.strip().upper() == 'END':
                break
            lines.append(line)
        except EOFError:
            break
    return '\n'.join(lines)

def query_llama(system_prompt, user_input):
    try:
        response = ollama.chat(model='llama3.2', messages=[
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': user_input}
        ])
        return response['message']['content']
    except Exception as e:
        return f"Error: {str(e)}\n\nMake sure Ollama is running."

def display_menu():
    console.print(BANNER, style="bold blue")
    table = Table(title="🏛️ Governance Advisory Modules", show_header=True, header_style="bold magenta")
    table.add_column("Option", style="cyan", width=8)
    table.add_column("Module", style="green", width=30)
    table.add_column("Description", style="white", width=40)
    for key, (name, _, desc) in MODULES.items():
        table.add_row(key, name, desc)
    table.add_row("0", "Exit", "Exit the application")
    console.print(table)

def run_module(module_key):
    name, key, desc = MODULES[module_key]
    console.print(Panel(f"🏛️ {name}", style="bold green"))
    user_input = get_multiline_input(f"Describe your {name.lower()} request:")
    with console.status(f"[bold green]Processing {name}..."):
        response = query_llama(SYSTEM_PROMPTS[key], user_input)
    console.print(Panel(Markdown(response), title=f"🏛️ {name} Results", border_style="green"))

def main():
    while True:
        display_menu()
        choice = Prompt.ask("\nSelect a module", choices=["0","1","2","3","4","5","6","7","8","9","10"])
        if choice == "0":
            console.print("\n[yellow]Thank you for using the Predictive Governance Advisory System![/yellow]")
            console.print("[dim]Author: Pranay M.[/dim]\n")
            break
        try:
            run_module(choice)
        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled.[/yellow]")
        except Exception as e:
            console.print(f"\n[red]Error: {str(e)}[/red]")
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
