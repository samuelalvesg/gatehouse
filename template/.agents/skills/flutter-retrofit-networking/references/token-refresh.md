# Token Refresh with One Retry

## Interceptor

```dart
class AuthInterceptor extends QueuedInterceptorsWrapper {
  AuthInterceptor({required this.retryDio, required this.readToken, required this.refreshToken});

  /// Same base options as the main client, without this interceptor.
  final Dio retryDio;
  final Future<String?> Function() readToken;
  final Future<String?> Function() refreshToken;

  static const _retriedKey = '_retriedAfterRefresh';

  @override
  void onRequest(RequestOptions options, RequestInterceptorHandler handler) async {
    final token = await readToken();
    if (token != null) options.headers['Authorization'] = 'Bearer $token';
    handler.next(options);
  }

  @override
  void onError(DioException err, ErrorInterceptorHandler handler) async {
    final alreadyRetried = err.requestOptions.extra[_retriedKey] == true;
    if (err.response?.statusCode != 401 || alreadyRetried) {
      return handler.next(err);
    }
    try {
      final stored = await readToken();
      final sent = err.requestOptions.headers['Authorization'];
      // Another queued request may already have refreshed the token.
      final newToken = stored != null && sent != 'Bearer $stored' ? stored : await refreshToken();
      if (newToken == null) return handler.next(err);

      final retry = err.requestOptions
        ..headers['Authorization'] = 'Bearer $newToken'
        ..extra[_retriedKey] = true;
      handler.resolve(await retryDio.fetch<dynamic>(retry));
    } on DioException catch (e) {
      handler.next(e);
    } catch (_) {
      handler.next(err);
    }
  }
}
```

## Why these choices

- `QueuedInterceptorsWrapper` handles errors one at a time. Comparing the sent token with the stored one lets later 401s reuse the new token instead of refreshing again.
- The repeat goes through `retryDio`. On the same client, a failing repeat would wait in the error queue behind the handler that is waiting for it.
- `refreshToken` stores the new token before returning it, and calls the server through a client without this interceptor.
- This example was reviewed by reading, not compiled. Test two concurrent 401s and a failing repeat. A request with a streamed body (`FormData`) needs the body rebuilt before the repeat.
- The flag in `extra` limits the repeat to one attempt. A second 401 returns to the caller as an error.
- If the refresh itself fails, the original 401 is returned. The caller then decides to sign the user out.
