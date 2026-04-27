ax = df['child_mort'].plot(kind='kde', title='Child mortality')
ax.set_xlabel('Child mortality (>5 years old) per 1000 births')
plt.show() 