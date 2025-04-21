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

# Create the Gradio interface
iface = gr.Interface(
    fn=annotate_vcf,
    inputs=gr.File(label="Upload VCF File", file_types=[".vcf", ".gz"]),
    outputs=gr.File(label="Download Annotated VCF"),
    title="VCF File Annotation Tool",
    description="Upload your VCF file to get a ClinVar annotated version.",
    examples=None,
    cache_examples=False
)

# Launch the application
if __name__ == "__main__":
    iface.launch(
        show_error=True,
        server_name="0.0.0.0", 
        server_port=7860
    ) 