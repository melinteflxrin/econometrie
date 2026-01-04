# ECONOMETRICS PROJECT - R STUDIO ANALYSIS SCRIPT
# Regional Innovation & Business (2023 Data)
# ================================================

# Clear environment
rm(list = ls())

# Set working directory (adjust path as needed)
# setwd("d:/@VSCODE PROJECTS/econometrie")

# ================================================
# 1. LOAD DATA
# ================================================

# Load the cleaned dataset
data <- read.csv("data/cleaned_dataset_2023.csv")

# Display first few rows
head(data)

# Display structure
str(data)

# ================================================
# 2. DESCRIPTIVE STATISTICS
# ================================================

# Summary statistics
summary(data)

# Mean of each variable
colMeans(data[, c("Enterprise_Birth_Rate", "HighTech_Employment", 
                  "RD_Expenditure", "Tertiary_Education", 
                  "Internet_Access", "Capital_Region")])

# Standard deviation
sapply(data[, c("Enterprise_Birth_Rate", "HighTech_Employment", 
                "RD_Expenditure", "Tertiary_Education", 
                "Internet_Access")], sd)

# Median
sapply(data[, c("Enterprise_Birth_Rate", "HighTech_Employment", 
                "RD_Expenditure", "Tertiary_Education", 
                "Internet_Access")], median)

# ================================================
# 3. CORRELATION ANALYSIS
# ================================================

# Correlation matrix (excluding NUTS_Code)
cor_matrix <- cor(data[, c("Enterprise_Birth_Rate", "HighTech_Employment", 
                           "RD_Expenditure", "Tertiary_Education", 
                           "Internet_Access", "Capital_Region")])
print(cor_matrix)

# Install and load corrplot for visualization (if needed)
# install.packages("corrplot")
# library(corrplot)
# corrplot(cor_matrix, method = "number")

# ================================================
# 4. REGRESSION MODEL 1 (WITH DUMMY VARIABLE)
# ================================================

# Model with Capital_Region dummy variable
model1 <- lm(Enterprise_Birth_Rate ~ HighTech_Employment + RD_Expenditure + 
             Tertiary_Education + Internet_Access + Capital_Region, 
             data = data)

# Display results
summary(model1)

# Confidence intervals
confint(model1, level = 0.95)

# ================================================
# 5. REGRESSION MODEL 2 (WITHOUT DUMMY VARIABLE)
# ================================================

# Model without Capital_Region dummy variable
model2 <- lm(Enterprise_Birth_Rate ~ HighTech_Employment + RD_Expenditure + 
             Tertiary_Education + Internet_Access, 
             data = data)

# Display results
summary(model2)

# Confidence intervals
confint(model2, level = 0.95)

# ================================================
# 6. MODEL COMPARISON
# ================================================

# Compare R-squared values
cat("\nModel 1 R-squared:", summary(model1)$r.squared, "\n")
cat("Model 2 R-squared:", summary(model2)$r.squared, "\n")

# Compare Adjusted R-squared values
cat("\nModel 1 Adjusted R-squared:", summary(model1)$adj.r.squared, "\n")
cat("Model 2 Adjusted R-squared:", summary(model2)$adj.r.squared, "\n")

# F-test for nested models
anova(model2, model1)

# ================================================
# 7. ASSUMPTION TESTING - MODEL 1
# ================================================

# 7.1 NORMALITY OF RESIDUALS
# ---------------------------
# Shapiro-Wilk test
shapiro.test(residuals(model1))
# H0: Residuals are normally distributed
# If p > 0.05: fail to reject H0 (residuals are normal)

# Q-Q Plot
qqnorm(residuals(model1))
qqline(residuals(model1), col = "red")

# Histogram of residuals
hist(residuals(model1), breaks = 20, main = "Histogram of Residuals", 
     xlab = "Residuals", col = "lightblue")

# 7.2 HOMOSCEDASTICITY (Constant Variance)
# -----------------------------------------
# Breusch-Pagan test
# install.packages("lmtest")
library(lmtest)
bptest(model1)
# H0: Homoscedasticity (constant variance)
# If p > 0.05: fail to reject H0 (homoscedasticity holds)

# Residuals vs Fitted plot
plot(fitted(model1), residuals(model1), 
     main = "Residuals vs Fitted Values",
     xlab = "Fitted Values", ylab = "Residuals")
abline(h = 0, col = "red")

# 7.3 AUTOCORRELATION
# -------------------
# Durbin-Watson test
dwtest(model1)
# H0: No autocorrelation
# If p > 0.05: fail to reject H0 (no autocorrelation)

# 7.4 MULTICOLLINEARITY
# ----------------------
# Variance Inflation Factor (VIF)
# install.packages("car")
library(car)
vif(model1)
# VIF < 5: No multicollinearity
# VIF 5-10: Moderate multicollinearity
# VIF > 10: High multicollinearity (problem)

# ================================================
# 8. ASSUMPTION TESTING - MODEL 2
# ================================================

# 8.1 NORMALITY OF RESIDUALS
shapiro.test(residuals(model2))

# Q-Q Plot
qqnorm(residuals(model2))
qqline(residuals(model2), col = "red")

# 8.2 HOMOSCEDASTICITY
bptest(model2)

# Residuals vs Fitted plot
plot(fitted(model2), residuals(model2), 
     main = "Residuals vs Fitted Values (Model 2)",
     xlab = "Fitted Values", ylab = "Residuals")
abline(h = 0, col = "red")

# 8.3 AUTOCORRELATION
dwtest(model2)

# 8.4 MULTICOLLINEARITY
vif(model2)

# ================================================
# 9. ADDITIONAL DIAGNOSTICS
# ================================================

# Influential observations
# Cook's distance
plot(cooks.distance(model1), type = "h", 
     main = "Cook's Distance (Model 1)",
     ylab = "Cook's Distance")
abline(h = 4/(nrow(data)-length(coef(model1))), col = "red", lty = 2)

# Leverage points
plot(hatvalues(model1), type = "h",
     main = "Leverage Points (Model 1)",
     ylab = "Leverage")

# ================================================
# 10. VISUALIZATIONS FOR PRESENTATION
# ================================================

# Scatterplot matrix
pairs(data[, c("Enterprise_Birth_Rate", "HighTech_Employment", 
               "RD_Expenditure", "Tertiary_Education", "Internet_Access")])

# Boxplot by Capital Region
boxplot(Enterprise_Birth_Rate ~ Capital_Region, data = data,
        main = "Enterprise Birth Rate by Capital Region",
        xlab = "Capital Region (0=No, 1=Yes)",
        ylab = "Enterprise Birth Rate (%)",
        col = c("lightblue", "lightgreen"))

# ================================================
# 11. EXPORT RESULTS
# ================================================

# Export Model 1 results to text file
sink("results_model1.txt")
cat("==========================================\n")
cat("REGRESSION MODEL 1 (WITH DUMMY VARIABLE)\n")
cat("==========================================\n\n")
summary(model1)
cat("\n\nCONFIDENCE INTERVALS:\n")
print(confint(model1, level = 0.95))
sink()

# Export Model 2 results to text file
sink("results_model2.txt")
cat("===========================================\n")
cat("REGRESSION MODEL 2 (WITHOUT DUMMY VARIABLE)\n")
cat("===========================================\n\n")
summary(model2)
cat("\n\nCONFIDENCE INTERVALS:\n")
print(confint(model2, level = 0.95))
sink()

cat("\n✓ Analysis complete! Results exported to text files.\n")

# ================================================
# END OF SCRIPT
# ================================================
