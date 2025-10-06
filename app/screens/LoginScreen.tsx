import { useNavigation } from '@react-navigation/native';
import React, { useState } from 'react';
import { Alert, Image, StyleSheet, Text, TextInput, TouchableOpacity, View } from 'react-native';
import { supabase } from '../../supabase';

const LoginScreen = () => {
  const navigation = useNavigation<any>();
  
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [loading, setLoading] = useState(false);

  const handleLogin = async () => {
    if (!email.trim() || !password) {
      Alert.alert('Error', 'Por favor, introduce tu correo y contraseña.');
      return;
    }
    setLoading(true);
    const { error } = await supabase.auth.signInWithPassword({
      email: email.trim(),
      password: password,
    });

    if (error) {
      Alert.alert('Error', 'Correo o contraseña incorrectos.');
    } else {
  
    }
    setLoading(false);
  };

  return (
    <View style={styles.container}>
      {/* --- Logo de la Aplicación --- */}
      <Image
        source={require('../../assets/pana-pay-logo.png')}
        style={styles.logo}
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

      {/* --- Botón para Iniciar Sesión --- */}
      <TouchableOpacity 
        style={styles.button} 
        onPress={handleLogin}
        disabled={loading}
      >
        <Text style={styles.buttonText}>
          {loading ? 'Entrando...' : 'Entrar'}
        </Text>
      </TouchableOpacity>

      {/* --- Botón para ir a la pantalla de Registro --- */}
      <TouchableOpacity 
        style={[styles.button, styles.buttonOutline]} 
        onPress={() => navigation.navigate('Register')}
        disabled={loading}
      >
        <Text style={styles.buttonOutlineText}>
          ¿No tienes cuenta? Regístrate
        </Text>
      </TouchableOpacity>
    </View>
  );
};

const styles = StyleSheet.create({
    container: {
        flex: 1,
        justifyContent: 'center',
        alignItems: 'center',
        backgroundColor: '#fff', 
        padding: 24,
    },
    logo: {
      width: 500,
      height: 300,
      resizeMode: 'contain',
      marginBottom: 0,
    },
    title: {
        fontSize: 28,
        fontWeight: 'bold',
        marginBottom: 0,
        color: '#333',
    },
    input: {
        width: '100%',
        height: 50,
        backgroundColor: '#F7F7F7',
        borderColor: '#E8E8E8',
        borderWidth: 1,
        borderRadius: 8,
        marginBottom: 16,
        paddingHorizontal: 15,
        fontSize: 16,
    },
    button: {
        backgroundColor: '#007AFF',
        width: '100%',
        paddingVertical: 15,
        borderRadius: 8,
        marginTop: 10,
        alignItems: 'center',
    },
    buttonText: {
        color: '#fff',
        fontSize: 18,
        fontWeight: '600',
    },
    buttonOutline: {
        backgroundColor: 'transparent',
        borderColor: '#007AFF',
        borderWidth: 2,
        marginTop: 12,
    },
    buttonOutlineText: {
        color: '#007AFF',
        fontSize: 18,
        fontWeight: '600',
    },
});

export default LoginScreen;