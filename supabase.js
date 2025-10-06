import { createClient } from '@supabase/supabase-js';
import 'react-native-url-polyfill/auto';
const supabaseUrl = 'https://yiqjagkrfppowbvyuhqw.supabase.co'; 
const supabaseAnonKey = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InlpcWphZ2tyZnBwb3didnl1aHF3Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTk0NDQ3MjgsImV4cCI6MjA3NTAyMDcyOH0.kXb-UKu16exfIIOb6inJNuBLYDlUzhnXW1rylVcaqWw'; 

export const supabase = createClient(supabaseUrl, supabaseAnonKey);