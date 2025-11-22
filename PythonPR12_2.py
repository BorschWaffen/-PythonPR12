import librosa
import librosa.display
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import os
import warnings
warnings.filterwarnings('ignore')

class AudioAnalyzer:
    def __init__(self):
        self.audio_data = None
        self.sample_rate = None
        self.features = {}
    
    def load_audio_file(self, audio_path):
        """
        Завантажує аудіофайл з перевіркою на помилки
        """
        try:
            if not os.path.exists(audio_path):
                raise FileNotFoundError(f"Файл {audio_path} не знайдено")
            
            print(f"Завантаження аудіофайлу: {audio_path}")
            y, sr = librosa.load(audio_path, sr=None)
            self.audio_data = y
            self.sample_rate = sr
            print(f"✓ Аудіофайл успішно завантажено")
            print(f"  Тривалість: {len(y)/sr:.2f} секунд")
            print(f"  Частота дискретизації: {sr} Hz")
            return True
            
        except Exception as e:
            print(f"✗ Помилка при завантаженні аудіофайлу: {str(e)}")
            return False
    
    def safe_float(self, value):
        """Безпечно перетворює значення у float"""
        try:
            if hasattr(value, '__iter__'):
                return float(np.mean(value))
            return float(value)
        except:
            return 0.0
    
    def extract_all_features(self):
        """
        Витягує всі характеристики аудіо
        """
        if self.audio_data is None:
            print("✗ Аудіодані не завантажені")
            return False
        
        try:
            print("\n--- Витяг характеристик ---")
            
            # Спектральні характеристики
            spectral_centroids = librosa.feature.spectral_centroid(y=self.audio_data, sr=self.sample_rate)[0]
            spectral_bandwidth = librosa.feature.spectral_bandwidth(y=self.audio_data, sr=self.sample_rate)[0]
            spectral_rolloff = librosa.feature.spectral_rolloff(y=self.audio_data, sr=self.sample_rate)[0]
            
            self.features['spectral_centroids'] = spectral_centroids
            self.features['spectral_bandwidth'] = spectral_bandwidth
            self.features['spectral_rolloff'] = spectral_rolloff
            
            print("✓ Спектральні характеристики витягнуті")
            
            # Тональні характеристики
            chroma_stft = librosa.feature.chroma_stft(y=self.audio_data, sr=self.sample_rate)
            self.features['chroma_stft'] = chroma_stft
            print("✓ Тональні характеристики витягнуті")
            
            # Ритмічні характеристики
            tempo, beats = librosa.beat.beat_track(y=self.audio_data, sr=self.sample_rate)
            self.features['tempo'] = tempo
            self.features['beats'] = beats
            print("✓ Ритмічні характеристики витягнуті")
            
            # MFCC
            mfccs = librosa.feature.mfcc(y=self.audio_data, sr=self.sample_rate, n_mfcc=13)
            self.features['mfcc'] = mfccs
            print("✓ MFCC характеристики витягнуті")
            
            return True
            
        except Exception as e:
            print(f"✗ Помилка при витягуванні характеристик: {str(e)}")
            return False
    
    def print_analysis_summary(self):
        """
        Виводить короткий звіт про аналіз
        """
        if not self.features:
            print("✗ Немає даних для аналізу")
            return
        
        print("\n" + "="*60)
        print("РЕЗУЛЬТАТИ АНАЛІЗУ АУДІОФАЙЛУ")
        print("="*60)
        
        # Безпечно отримуємо всі значення
        tempo = self.safe_float(self.features.get('tempo', 0))
        duration = len(self.audio_data) / self.sample_rate if self.audio_data is not None else 0
        
        mean_centroid = self.safe_float(self.features.get('spectral_centroids'))
        mean_bandwidth = self.safe_float(self.features.get('spectral_bandwidth'))
        mean_rolloff = self.safe_float(self.features.get('spectral_rolloff'))
        
        beats = self.features.get('beats', [])
        beats_count = len(beats) if hasattr(beats, '__len__') else 0
        
        print(f"Темп (BPM): {tempo:.1f}")
        print(f"Тривалість: {duration:.2f} сек")
        print(f"Кількість биттів: {beats_count}")
        print(f"Середній спектральний центроїд: {mean_centroid:.1f} Hz")
        print(f"Середня смуга пропускання: {mean_bandwidth:.1f} Hz")
        print(f"Середній спектральний roll-off: {mean_rolloff:.1f} Hz")
        print("="*60)
    
    def create_simple_visualization(self, output_dir="output"):
        """
        Створює просту візуалізацію
        """
        try:
            os.makedirs(output_dir, exist_ok=True)
            
            plt.figure(figsize=(12, 8))
            
            # Хвильова форма
            plt.subplot(2, 1, 1)
            librosa.display.waveshow(self.audio_data, sr=self.sample_rate)
            plt.title('Хвильова форма аудіо')
            plt.xlabel('Час (с)')
            plt.ylabel('Амплітуда')
            
            # Спектрограма
            plt.subplot(2, 1, 2)
            D = librosa.amplitude_to_db(np.abs(librosa.stft(self.audio_data)), ref=np.max)
            librosa.display.specshow(D, sr=self.sample_rate, x_axis='time', y_axis='log')
            plt.title('Спектрограма')
            plt.xlabel('Час (с)')
            plt.ylabel('Частота (Hz)')
            plt.colorbar(format='%+2.0f dB')
            
            plt.tight_layout()
            plt.savefig(f"{output_dir}/audio_analysis.png", dpi=150, bbox_inches='tight')
            plt.show()
            
            print(f"✓ Візуалізація збережена у {output_dir}/audio_analysis.png")
            
        except Exception as e:
            print(f"✗ Помилка при створенні візуалізації: {str(e)}")
    
    def save_results(self, output_dir="output"):
        """
        Зберігає результати аналізу
        """
        try:
            os.makedirs(output_dir, exist_ok=True)
            
            # Основні характеристики
            summary_data = {
                'Характеристика': [
                    'Темп (BPM)',
                    'Тривалість (сек)',
                    'Кількість биттів',
                    'Середній спектральний центроїд (Hz)',
                    'Середня смуга пропускання (Hz)',
                    'Середній спектральний roll-off (Hz)',
                    'Частота дискретизації (Hz)'
                ],
                'Значення': [
                    self.safe_float(self.features.get('tempo', 0)),
                    len(self.audio_data) / self.sample_rate if self.audio_data else 0,
                    len(self.features.get('beats', [])),
                    self.safe_float(self.features.get('spectral_centroids')),
                    self.safe_float(self.features.get('spectral_bandwidth')),
                    self.safe_float(self.features.get('spectral_rolloff')),
                    self.sample_rate
                ]
            }
            
            df = pd.DataFrame(summary_data)
            df.to_csv(f"{output_dir}/audio_analysis_results.csv", index=False, encoding='utf-8')
            
            print(f"✓ Результати збережені у {output_dir}/audio_analysis_results.csv")
            
        except Exception as e:
            print(f"✗ Помилка при збереженні результатів: {str(e)}")

def create_test_audio():
    """
    Створює простий тестовий аудіофайл
    """
    try:
        # Генерація простих звукових хвиль
        duration = 3  # секунди
        sample_rate = 22050
        t = np.linspace(0, duration, int(sample_rate * duration))
        
        # Проста мелодія
        signal = np.sin(2 * np.pi * 440 * t)  # Нота A (440 Hz)
        signal += 0.5 * np.sin(2 * np.pi * 550 * t)  # Нота C# (550 Hz)
        signal += 0.3 * np.sin(2 * np.pi * 660 * t)  # Нота E (660 Hz)
        
        # Нормалізація
        signal = signal / np.max(np.abs(signal))
        
        # Збереження як WAV файл (без додаткових бібліотек)
        from scipy.io import wavfile
        wavfile.write('test_audio.wav', sample_rate, (signal * 32767).astype(np.int16))
        
        print("✓ Тестовий аудіофайл 'test_audio.wav' створено!")
        print("  Тривалість: 3 секунди")
        print("  Частота дискретизації: 22050 Hz")
        return True
        
    except Exception as e:
        print(f"✗ Не вдалося створити тестовий файл: {str(e)}")
        print("  Спробуйте встановити scipy: pip install scipy")
        return False

def main():
    """
    Основна функція програми
    """
    print("🎵 АНАЛІЗАТОР АУДІОФАЙЛІВ")
    print("=" * 40)
    
    analyzer = AudioAnalyzer()
    
    while True:
        try:
            print("\nОберіть дію:")
            print("1. 📁 Проаналізувати аудіофайл")
            print("2. 🎹 Створити тестовий аудіофайл")
            print("3. 🚪 Вийти")
            
            choice = input("\nВаш вибір (1-3): ").strip()
            
            if choice == '3':
                print("Дякуємо за використання програми! 👋")
                break
                
            elif choice == '2':
                create_test_audio()
                
            elif choice == '1':
                audio_path = input("\nВведіть шлях до аудіофайлу: ").strip()
                
                if not audio_path:
                    print("✗ Будь ласка, введіть шлях до файлу")
                    continue
                
                # Завантаження та аналіз
                if analyzer.load_audio_file(audio_path):
                    if analyzer.extract_all_features():
                        analyzer.print_analysis_summary()
                        
                        # Запит на візуалізацію
                        viz = input("\nСтворити візуалізацію? (y/n): ").strip().lower()
                        if viz == 'y':
                            analyzer.create_simple_visualization()
                        
                        # Запит на збереження
                        save = input("\nЗберегти результати? (y/n): ").strip().lower()
                        if save == 'y':
                            analyzer.save_results()
                
            else:
                print("✗ Невірний вибір. Спробуйте ще раз.")
                
        except KeyboardInterrupt:
            print("\n\nПрограму перервано. До побачення! 👋")
            break
        except Exception as e:
            print(f"\n✗ Сталася помилка: {str(e)}")
            print("   Спробуйте ще раз з іншим файлом")

if __name__ == "__main__":
    main()