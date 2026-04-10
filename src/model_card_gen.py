"""Auto-generate model cards for ML models in Markdown format."""

from datetime import date

__version__ = "0.1.0"


class ModelCard:
    """Builder for ML model cards following the Model Card format."""

    def __init__(self, name):
        self.name = name
        self.description = ""
        self.version = "1.0"
        self.author = ""
        self.license = ""
        self.framework = ""
        self.task = ""
        self.dataset_name = ""
        self.dataset_url = ""
        self.metrics = {}
        self.intended_use = ""
        self.limitations = ""
        self.ethical_considerations = ""
        self.training_details = ""
        self.citation = ""
        self.tags = []

    def set_description(self, desc):
        self.description = desc
        return self

    def set_author(self, author):
        self.author = author
        return self

    def set_license(self, lic):
        self.license = lic
        return self

    def set_framework(self, fw):
        self.framework = fw
        return self

    def set_task(self, task):
        self.task = task
        return self

    def set_dataset(self, name, url=""):
        self.dataset_name = name
        self.dataset_url = url
        return self

    def add_metric(self, name, value):
        self.metrics[name] = value
        return self

    def set_intended_use(self, text):
        self.intended_use = text
        return self

    def set_limitations(self, text):
        self.limitations = text
        return self

    def set_ethical_considerations(self, text):
        self.ethical_considerations = text
        return self

    def set_training_details(self, text):
        self.training_details = text
        return self

    def set_citation(self, text):
        self.citation = text
        return self

    def add_tag(self, tag):
        self.tags.append(tag)
        return self

    def to_markdown(self):
        lines = []
        lines.append(f"# {self.name}")
        lines.append("")

        if self.tags:
            lines.append("**Tags:** " + ", ".join(f"`{t}`" for t in self.tags))
            lines.append("")

        if self.description:
            lines.append(self.description)
            lines.append("")

        # Model details
        lines.append("## Model Details")
        lines.append("")
        lines.append(f"- **Version:** {self.version}")
        if self.author:
            lines.append(f"- **Author:** {self.author}")
        if self.license:
            lines.append(f"- **License:** {self.license}")
        if self.framework:
            lines.append(f"- **Framework:** {self.framework}")
        if self.task:
            lines.append(f"- **Task:** {self.task}")
        lines.append(f"- **Date:** {date.today().isoformat()}")
        lines.append("")

        if self.dataset_name:
            lines.append("## Training Data")
            lines.append("")
            if self.dataset_url:
                lines.append(f"- **Dataset:** [{self.dataset_name}]({self.dataset_url})")
            else:
                lines.append(f"- **Dataset:** {self.dataset_name}")
            lines.append("")

        if self.training_details:
            lines.append("## Training Details")
            lines.append("")
            lines.append(self.training_details)
            lines.append("")

        if self.metrics:
            lines.append("## Evaluation Results")
            lines.append("")
            lines.append("| Metric | Value |")
            lines.append("|--------|-------|")
            for k, v in self.metrics.items():
                lines.append(f"| {k} | {v} |")
            lines.append("")

        if self.intended_use:
            lines.append("## Intended Use")
            lines.append("")
            lines.append(self.intended_use)
            lines.append("")

        if self.limitations:
            lines.append("## Limitations")
            lines.append("")
            lines.append(self.limitations)
            lines.append("")

        if self.ethical_considerations:
            lines.append("## Ethical Considerations")
            lines.append("")
            lines.append(self.ethical_considerations)
            lines.append("")

        if self.citation:
            lines.append("## Citation")
            lines.append("")
            lines.append("```")
            lines.append(self.citation)
            lines.append("```")
            lines.append("")

        return "\n".join(lines)

    def save(self, path="MODEL_CARD.md"):
        with open(path, "w") as f:
            f.write(self.to_markdown())


def quick_card(name, task, metrics, author="", license="MIT"):
    """Generate a minimal model card quickly."""
    card = ModelCard(name).set_task(task).set_author(author).set_license(license)
    for k, v in metrics.items():
        card.add_metric(k, v)
    return card.to_markdown()
