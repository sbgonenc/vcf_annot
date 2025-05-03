import gradio as gr
import os
import subprocess
import tempfile

from config import GFF_ANNOTATION, REFERENCE_GENOME, CLINVAR_VARIANTS

def annotate_vcf(vcf_file):
    if vcf_file is None:
        return None
        
    input_path = vcf_file
    out_put_tmp = tempfile.mkdtemp(prefix="vcf_annot_out")
    out_file_name = os.path.basename(vcf_file.name)
    output_path = os.path.join(out_put_tmp, f"{out_file_name.split('.')[0]}_annotated.{'.'.join(out_file_name.split('.')[1:])}")
    tmp_folder = tempfile.mkdtemp(prefix="vcf_annot")
    
    try:
        # Run the annotation script with all required parameters
        cmd = [
            "./annotate_vcf.sh",
            "-i", input_path,
            "-r", REFERENCE_GENOME,
            "-g", GFF_ANNOTATION,
            "-k", CLINVAR_VARIANTS,
            "-o", output_path,
            "-c", "2",
            "-t", tmp_folder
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
            
        # Check if index file exists
        index_path = f"{output_path}.tbi"
        if not os.path.exists(index_path):
            raise Exception(f"Index file was not created at {index_path}")
            
        return [output_path, index_path]
        
    except Exception as e:
        raise gr.Error(f"Error during annotation: {str(e)}")

# Create donation button HTML
github_button_html = """
<div style="text-align: center; margin-top: 20px; padding: 10px; border-top: 1px solid #ddd;">
<p style="margin-top: 10px;">
        <a href="https://github.com/sbgonenc/vcf_annot" target="_blank" style="display: inline-flex; align-items: center; text-decoration: none; color: #24292e; background-color: #f6f8fa; border: 1px solid #d1d5da; border-radius: 6px; padding: 5px 10px; font-size: 14px;">
            <svg height="16" viewBox="0 0 16 16" width="16" style="margin-right: 5px;"><path fill-rule="evenodd" d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"></path></svg>
            GitHub
        </a>
    </p>
    </div>
"""

donation_html = """
<div style="text-align: center; margin-top: 20px; padding: 10px; border-top: 1px solid #ddd;">
    <p style="font-weight: bold;">If you find this tool useful, consider supporting its development:</p>
    <div style="text-align: center; display: flex; justify-content: center;">
        <a href="https://ko-fi.com/sbgonenc" target="_blank">
            <img src="https://cdn.ko-fi.com/cdn/kofi2.png?v=3" height="36" width="auto" alt="Buy Me a Coffee on ko-fi.com" style="margin: 0 auto;" />
        </a>
    </div>
</div>
"""

disclaimer_html = """
<div style="text-align: center; margin-top: 20px; padding: 10px; border: 1px solid #f0ad4e; background-color: #DE5133; border-radius: 5px; font-weight: bold; color: #ffffff;">
    <p style="font-weight: bold; color: #030303;">Disclaimer:</p>
    <p>This tool is provided for research purposes only and should not be used for clinical diagnosis. 
    The accuracy and interpretation of the annotations are the sole responsibility of the users. 
    </p>
</div>
"""

# Create the Gradio interface
with gr.Blocks(title="VCF File Annotation Tool") as iface:
    gr.Markdown("# VCF File Annotation Tool")
    gr.Markdown("Upload your VCF file to get a ClinVar annotated version.")
    
    with gr.Row():
        with gr.Column():
            vcf_input = gr.File(label="Upload VCF File", file_types=[".vcf", ".gz"])
            submit_btn = gr.Button("Annotate VCF")
        
        with gr.Column():
            output_files = gr.Files(label="Download Annotated VCF and Index")
    
    submit_btn.click(
        fn=annotate_vcf,
        inputs=vcf_input,
        outputs=output_files
    )
    
    # Add github button
    gr.HTML(github_button_html)
    # Disclaimer
    gr.HTML(disclaimer_html)
    # Add donation button
    gr.HTML(donation_html)

# Launch the application
if __name__ == "__main__":
    iface.launch(
        show_error=True,
        server_name="0.0.0.0", 
        server_port=7860
    ) 