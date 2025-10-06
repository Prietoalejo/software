import React, { useEffect } from 'react';
import { ActivityIndicator, Animated, Image, StyleSheet, View } from 'react-native';

const SplashScreen = ({ navigation }: any) => {

  const fadeAnim = new Animated.Value(0);

  useEffect(() => {
    Animated.timing(fadeAnim, {
      toValue: 1,
      duration: 1500, // Duración del fade-in
      useNativeDriver: true,
    }).start();

    const timer = setTimeout(() => {
      // Navega a la pantalla de Login después de 3000 milisegundos (3 segundos)
      navigation.replace('Login');
    }, 3000); 

    return () => clearTimeout(timer);
  }, [navigation, fadeAnim]);

  return (
    <View style={styles.container}>
      <Animated.View style={{ opacity: fadeAnim }}>
        <Image
          source={require('../../assets/pana-pay-logo.png')}
          style={styles.logo}
        />
      </Animated.View>
      <ActivityIndicator size="large" color="#007AFF" style={styles.spinner} />
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
    backgroundColor: '#F7F5F2', 
  },
  logo: {
    width: 400,
    height: 400,
    resizeMode: 'contain',
  },
  spinner: {
    marginTop: 20, 
  }
});

export default SplashScreen;