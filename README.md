[Readme.md](https://github.com/user-attachments/files/24570688/Readme.md)
### File Location and purpose

merged.csv- This file contains data regarding TCS performance since the year 2019 (consists of OCHLV )


tcs_strategy_final.py- Contains Code for the modelling based on performance of TCS based on past years


sonata.csv- This file contains data regarding Sonata performance for the time period 1st November 2025-31st December 2025


signals_jan1_8.py- File to generate Signals for the time period 1st Jan-8th Jan based on csv of sonata for the past two months


signals_jan1_8.csv-Generated CSV file containing Signals For time period 1st Jan -8th Jan


sonata_predict_jan1_8.py-Code to assess portfolio performance from 1st Jan-8th Jan based on integrating signaling and backtesting .





# ML-Based Algorithmic Trading System Using FYERS API



### 1.Problem Overview



Historical daily OHLCV market data for both Tata Consultancy Services (TCS) and Sonata Software Ltd. is sourced exclusively through the FYERS API. TCS data is used for model training, while Sonata Software data is used for out-of-sample signal generation to evaluate cross-asset generalization.



### 2\. Data Source and Preprocessing



Historical OHLC market data is sourced through the FYERS API.



Preprocessing includes:



* Data cleaning
* Handling missing values
* Chronological ordering to prevent data leakage



### 3\. Feature Engineering Rationale



The following technical features were engineered to capture short-term market behavior:



* Daily returns to capture momentum
* 5-day moving average for short-term trend detection
* 10-day moving average for medium-term trend confirmation



These features are computationally efficient and interpretable, making them suitable for real-time deployment.



### 4\. Model Selection and Justification:



The prediction task is framed as a **directional classification problem**, where the model predicts short-horizon price movement and is rolled forward to generate signals across the required five-day prediction window (1st–8th January).



**Logistic Regression** was selected because:



* It is interpretable and robust
* Performs well on small-to-medium datasets
* Outputs probabilities that map directly to trading decisions



A **time-based train-test split** was used to preserve temporal order and avoid look-ahead bias.



### 5\. Trading Strategy and Signal Generation



The trained model outputs probabilities of upward price movement. Trading signals are generated using conservative probability thresholds:



* BUY if probability > 0.6
* SELL if probability < 0.4
* HOLD otherwise



This threshold-based approach reduces overtrading and improves signal reliability.



### 6\. Risk Management Approach



Risk management is incorporated through both implementation constraints and strategy design:



* Only one open position is allowed at any time
* Conservative signal thresholds filter low-confidence predictions
* Fixed capital base is assumed
* End-of-day prices are used for execution to reduce intraday noise



These controls limit downside risk and prevent overexposure.A fixed position size is used for all trades to ensure controlled exposure and reproducibility.



### 7\. Back testing Methodology and Performance Evaluation



Generated trading signals are evaluated using a back testing engine that simulates historical trades under realistic assumptions:



* Single position at a time
* Fixed position sizing
* End-of-day execution prices



Key metrics reported include:



* Total profit/loss
* Final capital
* Number of trades executed



In addition to absolute profit and trade count, the strategy is evaluated using directional accuracy and drawdown-based risk measures to assess signal quality and capital preservation.



### 8\. FYERS API Integration



The system is integrated with FYERS for:



* Authentication and session management
* Historical data fetching
* Trade execution based on generated signals



### 9\. Assumptions and Limitations



* Transaction costs and slippage are not currently modeled
* Feature set is limited to basic technical indicators
* Strategy performance depends on market conditions



The limited data horizon restricts model complexity and long-term generalization, emphasizing robustness over overfitting.



### 10\. Future Enhancements



* Inclusion of additional indicators
* Dynamic position sizing
* Stop-loss and take-profit rules
* Full live trading deployment using FYERS API





