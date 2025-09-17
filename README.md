# Invoice Extractor

Minimal open-source app to extract invoice data.

## Usage

1. Run `vagrant up` to start the VM.
2. SSH into VM: `vagrant ssh`
3. Run FastAPI backend:
   ```bash
   cd /vagrant/src/api && python3 main.py
   ```
4. In another terminal, run Streamlit UI:
   ```bash
   cd /vagrant/src/ui && streamlit run app.py --server.port=8501
   ```

Then open [http://localhost:8501](http://localhost:8501) to use the UI.
