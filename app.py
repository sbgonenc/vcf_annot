import gradio as gr
import os
import subprocess

from config import GFF_ANNOTATION, REFERENCE_GENOME, CLINVAR_VARIANTS

def annotate_vcf(vcf_file):
    if vcf_file is None:
        return None
        
    input_path = vcf_file
    output_path = f"annotated_{os.path.basename(vcf_file.name)}"
    
    try:
        # Run the annotation script with all required parameters
        cmd = [
            "./annotate_vcf.sh",
            "-i", input_path,
            "-r", REFERENCE_GENOME,
            "-g", GFF_ANNOTATION,
            "-k", CLINVAR_VARIANTS,
            "-o", output_path,
            "-c", "2"
        ]
        
        # Run the command and capture output
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        # Print debug information
        print(f"Command: {' '.join(cmd)}")
        print(f"Return code: {result.returncode}")
        print(f"stdout: {result.stdout}")
        print(f"stderr: {result.stderr}")
        
        if result.returncode != 0:
            raise Exception(f"Annotation failed:\nstdout: {result.stdout}\nstderr: {result.stderr}")
        
        # Check if output file exists
        if not os.path.exists(output_path):
            raise Exception(f"Output file was not created at {output_path}")
            
        return output_path
        
    except Exception as e:
        raise gr.Error(f"Error during annotation: {str(e)}")

# Create donation button HTML
#donation_html = """
#<div style="text-align: center; margin-top: 20px; padding: 10px; border-top: 1px solid #ddd;">
#    <p style="font-weight: bold;">If you find this tool useful, consider supporting its development:</p>
#    <a href="https://ko-fi.com/YOUR_USERNAME" target="_blank">
#        <img src="https://cdn.ko-fi.com/cdn/kofi2.png?v=3" height="18" alt="Buy Me a Coffee on ko-fi.com" />
#    </a>
#</div>
#"""

# Create the Gradio interface
with gr.Blocks(title="VCF File Annotation Tool") as iface:
    gr.Markdown("# VCF File Annotation Tool")
    gr.Markdown("Upload your VCF file to get a ClinVar annotated version.")
    
    with gr.Row():
        with gr.Column():
            vcf_input = gr.File(label="Upload VCF File", file_types=[".vcf", ".gz"])
            submit_btn = gr.Button("Annotate VCF")
        
        with gr.Column():
            output_file = gr.File(label="Download Annotated VCF")
    
    submit_btn.click(
        fn=annotate_vcf,
        inputs=vcf_input,
        outputs=output_file
    )
    
    # Add donation button
    #gr.HTML(donation_html)

# Launch the application
if __name__ == "__main__":
    iface.launch(
        show_error=True,
        server_name="0.0.0.0", 
        server_port=7860
    ) 