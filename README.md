# CatBoost Miner

A comprehensive machine learning framework for financial market analysis using CatBoost models with advanced technical analysis features. This project incorporates essential modules from the [m-marqx/ML-Miner](https://github.com/m-marqx/ML-Miner) repository for feature engineering and model training.

## Features

### 🚀 Core Capabilities

- **Advanced Feature Engineering**: 15+ technical analysis indicators
- **Dynamic Time Warping**: Advanced pattern matching for time series
- **CatBoost Integration**: Production-ready gradient boosting models
- **Feature Binning**: Automated quantile-based feature discretization
- **Model Evaluation**: Comprehensive performance metrics and backtesting

### 📊 Technical Indicators

- **RSI** (Relative Strength Index)
- **MACD** (Moving Average Convergence Divergence)
- **Stochastic Oscillator** (Slow %K and %D)
- **CCI** (Commodity Channel Index)
- **TSI** (True Strength Index)
- **TRIX** (Triple Exponential Moving Average)
- **SMIO** (SMI Ergotic Oscillator)
- **DIDI Index** (Multiple moving average analysis)
- **Bollinger Bands Trend**
- **DTW Distance Features** (Dynamic Time Warping with moving averages)

### 🔧 Utilities

- **Dynamic Time Warping**: Advanced sequence alignment and distance calculation
- **Feature Binning**: Quantile-based feature discretization
- **Logging**: Comprehensive logging system
- **Time Utilities**: Interval conversion functions

## Installation

1. Clone the repository:
```bash
git clone https://github.com/your-username/Catboost-Miner.git
cd Catboost-Miner
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Quick Start

### Basic Usage

```python
import pandas as pd
from machine_learning.model_features import ModelFeatures
from machine_learning.model_builder import model_creation

# Load your OHLCV data
data = pd.DataFrame({
    'open': [...],
    'high': [...],
    'low': [...],
    'close': [...],
    'volume': [...],
    'Target': [...]  # Your target variable
})

# Create features
model_features = ModelFeatures(
    dataset=data,
    test_index=int(len(data) * 0.7),
    bins=20,
    verbose=True
)

# Add technical indicators
model_features.create_rsi_feature(data['close'], length=14)
model_features.create_macd_feature(data['close'])
model_features.create_slow_stoch_feature('close')

# Train CatBoost model
feat_parameters = {
    'random_features': ['RSI', 'MACD', 'Stoch'],
    'random_source_price_rsi': 'close',
    'random_rsi_length': 14,
    # ... more parameters
}

hyperparams = {
    'iterations': 100,
    'learning_rate': 0.1,
    'depth': 6,
    'eval_metric': 'Logloss'
}

results = model_creation(
    feat_parameters=feat_parameters,
    hyperparams=hyperparams,
    test_index=int(len(data) * 0.7),
    dataframe=data
)
```

### Complete Example

Run the comprehensive example:

```bash
python example_usage.py
```

This demonstrates:
- Sample data generation
- Feature creation with multiple indicators
- CatBoost model training
- Performance evaluation
- Dynamic Time Warping analysis

## Project Structure

```
Catboost-Miner/
├── machine_learning/
│   ├── features/
│   │   ├── __init__.py
│   │   ├── features_binning.py      # Feature discretization
│   │   └── technical_analysis_features.py  # TA indicators
│   ├── __init__.py
│   ├── model_features.py            # Main feature creation class
│   ├── model_builder.py            # CatBoost model training
│   └── model_handler.py            # Model evaluation
├── utils/
│   ├── __init__.py
│   ├── dynamic_time_warping.py     # DTW implementation
│   ├── log_handler.py              # Logging utilities
│   └── time_utils.py               # Time conversion functions
├── custom_exceptions/
│   ├── __init__.py
│   └── invalid_arguments.py        # Custom exceptions
├── example_usage.py                # Complete usage example
├── requirements.txt                # Dependencies
└── README.md                       # This file
```

## Available Features

### ModelFeatures Class Methods

- `create_rsi_feature()` - RSI indicator
- `create_slow_stoch_feature()` - Stochastic oscillator
- `create_macd_feature()` - MACD indicator
- `create_cci_feature()` - CCI indicator
- `create_dtw_distance_feature()` - DTW-based features
- `create_tsi_feature()` - TSI indicator
- `create_trix_feature()` - TRIX indicator
- `create_smio_feature()` - SMIO indicator
- `create_didi_index_feature()` - DIDI index
- `create_bb_trend_feature()` - Bollinger Bands trend

### Model Builder Functions

- `calculate_model()` - Core model training function
- `model_creation()` - Comprehensive model creation with features
- `create_catboost_model()` - Simplified model creation

### Utilities

- `DynamicTimeWarping` - Advanced sequence alignment
- `feature_binning()` - Quantile-based discretization
- `create_logger()` - Logging configuration
- `interval_to_milliseconds()` - Time conversion

## Advanced Configuration

### Feature Parameters Example

```python
feat_parameters = {
    'random_features': ['RSI', 'MACD', 'Stoch', 'CCI', 'DTW', 'TSI'],

    # RSI parameters
    'random_source_price_rsi': 'close',
    'random_binnings_qty_rsi': 20,
    'random_rsi_length': 14,

    # MACD parameters
    'random_macd_fast_length': 12,
    'random_macd_slow_length': 26,
    'random_macd_signal_length': 9,

    # DTW parameters
    'random_moving_averages': ['sma', 'ema', 'rma'],
    'random_moving_averages_length': 20,

    # Add more parameters as needed...
}
```

### CatBoost Hyperparameters

```python
hyperparams = {
    'iterations': 500,
    'learning_rate': 0.08,
    'depth': 7,
    'eval_metric': 'Logloss',
    'random_seed': 42,
    'use_best_model': True,
    'l2_leaf_reg': 3,
    'bootstrap_type': 'Bernoulli',
    'subsample': 0.8,
}
```

## Performance Metrics

The framework provides comprehensive model evaluation:

- **Returns Analysis**: Strategy returns vs buy-and-hold
- **Sharpe Ratio**: Risk-adjusted returns
- **Maximum Drawdown**: Worst-case performance
- **Win Rate**: Percentage of profitable trades
- **Feature Importance**: CatBoost feature rankings

## Contributing

This project adapts modules from [m-marqx/ML-Miner](https://github.com/m-marqx/ML-Miner). Contributions are welcome:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## Dependencies

### Core Requirements
- `catboost>=1.2` - Gradient boosting framework
- `pandas>=1.5.0` - Data manipulation
- `numpy>=1.21.0` - Numerical computing
- `tradingview-indicators>=0.1.0` - Technical analysis
- `fastdtw>=0.3.4` - Dynamic Time Warping

### Optional Dependencies
- `matplotlib`, `seaborn`, `plotly` - Visualization
- `jupyter` - Notebook support
- `yfinance`, `ccxt` - Financial data sources

See `requirements.txt` for complete list.

## License

This project adapts code from [m-marqx/ML-Miner](https://github.com/m-marqx/ML-Miner). Please refer to the original repository for licensing information.

## Acknowledgments

- **Original Author**: [m-marqx](https://github.com/m-marqx) for the ML-Miner framework
- **CatBoost Team**: For the excellent gradient boosting library
- **Technical Analysis Community**: For indicator implementations

## Disclaimer

This software is for educational and research purposes. Not financial advice. Always perform your own analysis before making investment decisions.
Catboost model trainer using Random Search for feature and hyperparameters
