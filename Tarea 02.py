import numpy as np

def rotar_simple(x, y, z, angulo, eje):
   
    if eje == 'x':
        # Rotación alrededor de X: x no cambia, y y z rotan
        return np.array([
            x,
            y * np.cos(angulo) - z * np.sin(angulo),
            y * np.sin(angulo) + z * np.cos(angulo)
        ])
    
    elif eje == 'y':
        # Rotación alrededor de Y: y no cambia, x y z rotan
        return np.array([
            x * np.cos(angulo) + z * np.sin(angulo),
            y,
            -x * np.sin(angulo) + z * np.cos(angulo)
        ])
    
    elif eje == 'z':
        # Rotación alrededor de Z: z no cambia, x y y rotan
        return np.array([
            x * np.cos(angulo) - y * np.sin(angulo),
            x * np.sin(angulo) + y * np.cos(angulo),
            z
        ])
    
    else:
        raise ValueError("Eje debe ser 'x', 'y' o 'z'")

# Ejemplo de uso
if __name__ == "__main__":
    punto = (1, 0, 0)
    resultado = rotar_simple(1, 0, 0, np.pi/2, 'z')
    print(f"Punto original: {punto}")
    print(f"Rotado 90° alrededor de Z: {resultado}")