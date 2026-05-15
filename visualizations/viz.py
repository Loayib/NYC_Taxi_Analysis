import matplotlib.pyplot as plt
import seaborn as sns

class TaxiViz:

    def __init__(self, figsize=(10, 6), palette="viridis", save_dir="../visualizations"):
        self.figsize = figsize
        self.palette = palette
        self.save_dir = save_dir

    def _finalize(self, ax, title, xlabel, ylabel, filename=None):
        ax.set_title(title)
        ax.set_xlabel(xlabel)
        ax.set_ylabel(ylabel)
        plt.tight_layout()
        if filename:
            plt.savefig(f"{self.save_dir}/{filename}")
        plt.show()

    def plot_histogram(self, df, column, bins=50, title='', xlabel='', filename=None):
        fig, ax = plt.subplots(figsize=self.figsize)
        ax.hist(df[column], bins=bins, edgecolor='white')
        self._finalize(ax, title=title, xlabel=xlabel, ylabel='Frequency', filename=filename)

    def plot_borough_bar(self, df, metric, title='', xlabel='', filename=None):
        borough_data = df.groupby('PU_Borough')[metric].mean()
        fig, ax = plt.subplots(figsize=self.figsize)
        ax.barh(borough_data.index, borough_data.values)
        self._finalize(ax, title=title, xlabel=xlabel, ylabel='Borough', filename=filename)

    def plot_value_counts(self, df, column, mapping=None, title='', xlabel='Count', ylabel='', filename=None):
        series = df[column]
        if mapping:
            series = series.map(mapping)
        counts = series.value_counts()
        fig, ax = plt.subplots(figsize=self.figsize)
        ax.barh(counts.index.astype(str), counts.values)
        ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'{int(x):,}'))
        self._finalize(ax, title=title, xlabel=xlabel, ylabel=ylabel, filename=filename)

    def plot_hourly_demand(self, df, x_col='hour', y_col='trip_count', title='Hourly Demand', filename=None):
        fig, ax = plt.subplots(figsize=self.figsize)
        ax.plot(df[x_col], df[y_col])
        self._finalize(ax, title=title, xlabel='Hour', ylabel='Trip Count', filename=filename)

    def plot_elbow(self, k_range, inertias, title='Elbow Method', filename=None):
        fig, ax = plt.subplots(figsize=self.figsize)
        ax.plot(k_range, inertias, marker='o')
        self._finalize(ax, title=title, xlabel='K', ylabel='Inertia', filename=filename)

    def plot_silhouette(self, k_range, scores, title='Silhouette Scores', filename=None):
        fig, ax = plt.subplots(figsize=self.figsize)
        ax.plot(k_range, scores, marker='o')
        self._finalize(ax, title=title, xlabel='K', ylabel='Silhouette Score', filename=filename)

    def plot_feature_importance(self, importances, title='Feature Importance', filename=None):
        
        fig, ax = plt.subplots(figsize=self.figsize)
        ax.barh(importances.index, importances.values)
        self._finalize(ax, title=title, xlabel='Importance', ylabel='Feature', filename=filename)

    def plot_heatmap(self, pivot, title='', xlabel='', ylabel='', filename=None):
        fig, ax = plt.subplots(figsize=self.figsize)
        sns.heatmap(pivot, cmap=self.palette, ax=ax)
        self._finalize(ax, title=title, xlabel=xlabel, ylabel=ylabel, filename=filename)

    def plot_zone_scatter(self, df, x_col, y_col, size_col=None, hue_col=None, title='', filename=None):
        fig, ax = plt.subplots(figsize=self.figsize)
        sns.scatterplot(data=df, x=x_col, y=y_col, size=size_col, hue=hue_col,
                        sizes=(50, 500), palette=self.palette, ax=ax)
        self._finalize(ax, title=title, xlabel=x_col, ylabel=y_col, filename=filename)

    def plot_hourly_by_type(self, df, x_col='hour', y_col='revenue_per_min',
                            hue_col='trip_type', title='', filename=None):
        fig, ax = plt.subplots(figsize=self.figsize)
        sns.lineplot(data=df, x=x_col, y=y_col, hue=hue_col, palette=self.palette, ax=ax)
        self._finalize(ax, title=title, xlabel='Hour', ylabel='Revenue per Minute', filename=filename)

    def plot_per_trip_economics_normalized(self, df, x_col='hour', y_col='normalized_value',hue_col='metric', title='Hourly Revenue Efficiency',filename=None):
        
        fig, ax = plt.subplots(figsize=self.figsize)
        sns.lineplot(data=df, x=x_col, y=y_col, hue=hue_col, marker='o',
                     palette=self.palette, ax=ax)
        self._finalize(ax, title=title, xlabel='Hour', ylabel='Normalized Value', filename=filename)

    def plot_cluster_profile(self, profile_df, title='Cluster Profile', filename=None):
       
        fig, ax = plt.subplots(figsize=self.figsize)
        sns.heatmap(profile_df, annot=True, fmt='.2f', cmap=self.palette, ax=ax)
        self._finalize(ax, title=title, xlabel='Feature', ylabel='Cluster', filename=filename)

    def plot_model_comparison(self, metrics_df, model_col='model', metric='R2',
                              title='Model Comparison', filename=None):
        fig, ax = plt.subplots(figsize=self.figsize)
        ax.barh(metrics_df[model_col], metrics_df[metric])
        self._finalize(ax, title=title, xlabel=metric, ylabel='Model', filename=filename)

    def plot_demand_vs_revenue_dual(self, df, x_col='hour', demand_col='demand',
                                    revenue_col='revenue', title='Hourly Demand vs Revenue',
                                    filename=None):
       
        fig, ax1 = plt.subplots(figsize=self.figsize)
        ax2 = ax1.twinx()
        sns.lineplot(data=df, x=x_col, y=demand_col, ax=ax1, color='red', label='Demand')
        sns.lineplot(data=df, x=x_col, y=revenue_col, ax=ax2, color='blue', label='Revenue')
        ax1.set_xlabel('Hour')
        ax1.set_ylabel('Demand', color='red')
        ax2.set_ylabel('Revenue', color='blue')
        ax1.set_title(title)
        plt.tight_layout()
        if filename:
            plt.savefig(f"{self.save_dir}/{filename}")
        plt.show()
