import { useNavigation } from '@react-navigation/native';
import React, { useState } from 'react';
import { Alert, StyleSheet, Text, TextInput, TouchableOpacity, View } from 'react-native';
import { supabase } from '../../supabase';

const RegisterScreen = () => {
  const navigation = useNavigation<any>();
  
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [username, setUsername] = useState(''); // Nuevo estado para el nombre de usuario
  const [loading, setLoading] = useState(false);

  const handleSignUp = async () => {
    if (!username.trim() || !email.trim() || !password) {
      Alert.alert('Campos incompletos', 'Por favor, rellena todos los campos.');
      return;
    }
    setLoading(true);

    try {
      // PASO 1: VERIFICAR EMAIL Y USERNAME EN LA TABLA 'PROFILES'
      // Hacemos una sola consulta para ver si alguno de los dos ya existe.
      const { data: existingUsers, error: checkError } = await supabase
        .from('profiles')
        .select('username, email')
        .or(`email.eq.${email.trim()},username.eq.${username.trim()}`);

      if (checkError) {
        // Si hay un error en la consulta, lo mostramos
        throw checkError;
      }

      if (existingUsers && existingUsers.length > 0) {
        // Si la consulta devuelve algo, verificamos qué fue lo que coincidió
        const isEmailTaken = existingUsers.some(user => user.email === email.trim());
        if (isEmailTaken) {
          Alert.alert('Error', 'Este correo electrónico ya está en uso.');
        } else {
          Alert.alert('Error', 'Este nombre de usuario ya está en uso.');
        }
        setLoading(false);
        return; // Detenemos la ejecución
      }

      // PASO 2: SI AMBOS ESTÁN LIBRES, PROCEDER CON EL REGISTRO
      const { error: signUpError } = await supabase.auth.signUp({
        email: email.trim(),
        password: password,
        options: {
          data: {
            username: username.trim(),
          },
        },
      });

      if (signUpError) {
        // Si signUp da un error inesperado, lo mostramos
        throw signUpError;
      }

      // Si todo sale bien, es un usuario 100% nuevo
      Alert.alert('Éxito', '¡Usuario registrado! Revisa tu correo para confirmar la cuenta.');
      navigation.navigate('Login');

    } catch (error: any) {
      Alert.alert('Error', error.message || 'Ocurrió un error inesperado.');
    } finally {
      setLoading(false);
    }
};

  return (
    <View style={styles.container}>
      <Text style={styles.title}>Crear Cuenta</Text>
      
      {/* Input para el Nombre de Usuario */}
      <TextInput 
        style={styles.input} 
        placeholder="Nombre de usuario"
        autoCapitalize="none"
        value={username}
        onChangeText={setUsername}
      />

      <TextInput 
        style={styles.input} 
        placeholder="Correo electrónico" 
        keyboardType="email-address"
        autoCapitalize="none"
        value={email}
        onChangeText={setEmail}
      />
      
      <TextInput 
        style={styles.input} 
        placeholder="Contraseña" 
        secureTextEntry 
        value={password}
        onChangeText={setPassword}
      />

      <TouchableOpacity 
        style={styles.button} 
        onPress={handleSignUp}
        disabled={loading}
      >
        <Text style={styles.buttonText}>
          {loading ? 'Creando cuenta...' : 'Crear Cuenta'}
        </Text>
      </TouchableOpacity>
      
      {/* Botón para volver al Login */}
      <TouchableOpacity 
        style={[styles.button, styles.buttonOutline]} 
        onPress={() => navigation.navigate('Login')}
        disabled={loading}
      >
        <Text style={styles.buttonOutlineText}>¿Ya tienes cuenta? Inicia sesión</Text>
      </TouchableOpacity>
    </View>
  );
};

// Puedes usar los mismos estilos de LoginScreen o ajustarlos
const styles = StyleSheet.create({
    container: {
        flex: 1,
        justifyContent: 'center',
        alignItems: 'center',
        backgroundColor: '#fff',
        padding: 24,
    },
    title: {
        fontSize: 28,
        fontWeight: 'bold',
        marginBottom: 32,
        color: '#007AFF',
    },
    input: {
        width: '100%',
        height: 48,
        borderColor: '#ccc',
        borderWidth: 1,
        borderRadius: 8,
        marginBottom: 16,
        paddingHorizontal: 12,
        fontSize: 16,
        backgroundColor: '#f9f9f9',
    },
    button: {
        backgroundColor: '#007AFF',
        width: '100%',
        paddingVertical: 14,
        borderRadius: 8,
        marginTop: 8,
        alignItems: 'center',
    },
    buttonText: {
        color: '#fff',
        fontSize: 18,
        fontWeight: 'bold',
    },
    buttonOutline: {
        backgroundColor: 'transparent',
        borderColor: '#007AFF',
        borderWidth: 2,
    },
    buttonOutlineText: {
        color: '#007AFF',
        fontSize: 18,
        fontWeight: 'bold',
    },
});

export default RegisterScreen;