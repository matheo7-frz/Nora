// Petit pont entre Java et Vosk (reconnaissance vocale hors ligne, licence Apache 2.0). N'utilise aucune libc.
#include <jni.h>
typedef struct M M; typedef struct R R;
M *vosk_model_new(const char *); int vosk_model_find_word(M *, const char *);
R *vosk_recognizer_new(M *, float); R *vosk_recognizer_new_grm(M *, float, const char *);
int vosk_recognizer_accept_waveform_s(R *, const short *, int);
const char *vosk_recognizer_partial_result(R *); const char *vosk_recognizer_result(R *); const char *vosk_recognizer_final_result(R *);
void vosk_recognizer_reset(R *); void vosk_recognizer_free(R *); void vosk_set_log_level(int); void vosk_recognizer_set_words(R *, int);
#define F(r, n) JNIEXPORT r JNICALL Java_be_math0235_nora_Vosk_##n
#define S(n, x) const char *x = (*e)->GetStringUTFChars(e, n, 0)
#define X(n, x) (*e)->ReleaseStringUTFChars(e, n, x)
F(jlong, model)(JNIEnv *e, jclass c, jstring p) { S(p, s); vosk_set_log_level(-1); M *m = vosk_model_new(s); X(p, s); return (jlong)m; }
F(jint, word)(JNIEnv *e, jclass c, jlong m, jstring w) { S(w, s); int r = vosk_model_find_word((M *)m, s); X(w, s); return r; }
F(jlong, rec)(JNIEnv *e, jclass c, jlong m, jstring g) { if (!g) return (jlong)vosk_recognizer_new((M *)m, 16000.f); S(g, s); R *r = vosk_recognizer_new_grm((M *)m, 16000.f, s); X(g, s); return (jlong)r; }
F(void, words)(JNIEnv *e, jclass c, jlong r) { vosk_recognizer_set_words((R *)r, 1); }
F(jint, feed)(JNIEnv *e, jclass c, jlong r, jshortArray a, jint n) { jshort *b = (*e)->GetShortArrayElements(e, a, 0); int k = vosk_recognizer_accept_waveform_s((R *)r, b, n); (*e)->ReleaseShortArrayElements(e, a, b, JNI_ABORT); return k; }
F(jstring, partial)(JNIEnv *e, jclass c, jlong r) { return (*e)->NewStringUTF(e, vosk_recognizer_partial_result((R *)r)); }
F(jstring, result)(JNIEnv *e, jclass c, jlong r) { return (*e)->NewStringUTF(e, vosk_recognizer_result((R *)r)); }
F(jstring, fin)(JNIEnv *e, jclass c, jlong r) { return (*e)->NewStringUTF(e, vosk_recognizer_final_result((R *)r)); }
F(void, reset)(JNIEnv *e, jclass c, jlong r) { vosk_recognizer_reset((R *)r); }
F(void, free)(JNIEnv *e, jclass c, jlong r) { vosk_recognizer_free((R *)r); }
