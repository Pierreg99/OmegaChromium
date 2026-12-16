package it.cryopg.omegachromium;

import android.app.Activity;
import android.os.Bundle;
import android.graphics.Color;
import android.webkit.*;
import android.widget.*;
import java.net.URI;

public class MainActivity extends Activity {
    private WebView web;
    private EditText address;

    static boolean allowed(String value) {
        try {
            if (value.indexOf('\\') >= 0 || value.codePoints().anyMatch(c -> Character.isWhitespace(c) || Character.isISOControl(c))) return false;
            URI uri = new URI(value);
            return "https".equalsIgnoreCase(uri.getScheme()) && uri.getHost() != null
                && uri.getUserInfo() == null && uri.getPort() != 0 && uri.getPort() <= 65535;
        } catch (Exception e) { return false; }
    }

    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setBackgroundColor(Color.rgb(11, 16, 32));
        TextView header = new TextView(this);
        header.setText("Ω  OMEGA NEXUS");
        header.setTextColor(Color.CYAN);
        header.setTextSize(22);
        root.addView(header);
        LinearLayout bar = new LinearLayout(this);
        address = new EditText(this);
        address.setSingleLine(true);
        address.setHint("https://example.org");
        address.setInputType(android.text.InputType.TYPE_CLASS_TEXT | android.text.InputType.TYPE_TEXT_VARIATION_URI);
        bar.addView(address, new LinearLayout.LayoutParams(0, -2, 1));
        Button go = new Button(this); go.setText("Go"); bar.addView(go);
        Button back = new Button(this); back.setText("Back"); bar.addView(back);
        root.addView(bar);
        web = new WebView(this);
        WebSettings settings = web.getSettings();
        settings.setJavaScriptEnabled(true);
        settings.setAllowFileAccess(false);
        settings.setAllowContentAccess(false);
        settings.setJavaScriptCanOpenWindowsAutomatically(false);
        settings.setSupportMultipleWindows(false);
        settings.setMixedContentMode(WebSettings.MIXED_CONTENT_NEVER_ALLOW);
        settings.setSafeBrowsingEnabled(true);
        CookieManager.getInstance().setAcceptThirdPartyCookies(web, false);
        web.setWebChromeClient(new WebChromeClient() {
            @Override public void onPermissionRequest(PermissionRequest request) { request.deny(); }
        });
        web.setWebViewClient(new WebViewClient() {
            @Override public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) {
                return request.isForMainFrame() && !allowed(request.getUrl().toString());
            }
            @Override public void onPageFinished(WebView view, String url) { address.setText(url); }
        });
        go.setOnClickListener(v -> {
            String target = address.getText().toString().trim();
            if (!target.contains(":")) target = "https://" + target;
            if (allowed(target)) web.loadUrl(target);
            else address.setError("HTTPS address required");
        });
        back.setOnClickListener(v -> { if (web.canGoBack()) web.goBack(); });
        root.addView(web, new LinearLayout.LayoutParams(-1, 0, 1));
        setContentView(root);
    }

    @Override protected void onDestroy() {
        if (web != null) {
            ((android.view.ViewGroup) web.getParent()).removeView(web);
            web.destroy();
        }
        super.onDestroy();
    }
}
