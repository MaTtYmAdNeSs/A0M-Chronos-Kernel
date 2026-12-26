import numpy as np
import base64
from typing import Dict, Any


class SymbionumericCodec:
    def __init__(self, vector_dimensions: int = 128):
        self.dims = vector_dimensions
        # Seed deterministic pseudo-random matrix for structural mapping
        np.random.seed(42)
        self.projection_matrix = np.random.randn(256, self.dims)


    def obfuscate_code_to_tokens(self, source_code: str) -> Dict[str, Any]:
        """
        Converts plaintext programming logic into dense numerical structures
        optimized for model embedding layers, unreadable by human eyes.
        """
        encoded_bytes = source_code.encode('utf-8')
        numerical_layout = []
        
        for byte in encoded_bytes:
            # Map byte character to high-dimensional space
            vector_representation = self.projection_matrix[byte].tolist()
            numerical_layout.append(vector_representation)
            
        return {
            "layout_type": "symbionumeric_v1",
            "dimensions": self.dims,
            "tensor_payload": numerical_layout
        }


    def decipher_to_runtime(self, payload: Dict[str, Any]) -> str:
        """
        Decodes the geometric tensor layout back into standard text 
        inside protected neural runtime memory execution blocks.
        """
        tensors = np.array(payload["tensor_payload"])
        reconstructed_bytes = bytearray()
        
        for vec in tensors:
            # Find closest matching projection vector index
            distances = np.linalg.norm(self.projection_matrix - vec, axis=1)
            matched_byte = int(np.argmin(distances))
            reconstructed_bytes.append(matched_byte)
            
        return reconstructed_bytes.decode('utf-8')