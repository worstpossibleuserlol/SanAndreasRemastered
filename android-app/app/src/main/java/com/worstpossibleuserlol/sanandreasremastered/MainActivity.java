package com.worstpossibleuserlol.sanandreasremastered;

import android.app.Activity;
import android.content.Intent;
import android.content.pm.ApplicationInfo;
import android.content.pm.PackageInfo;
import android.content.pm.PackageManager;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.view.Gravity;
import android.view.View;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.ProgressBar;
import android.widget.ScrollView;
import android.widget.TextView;

import java.util.Enumeration;
import java.util.zip.ZipEntry;
import java.util.zip.ZipFile;

public final class MainActivity extends Activity {
    private static final String GAME_PACKAGE = "com.rockstargames.gtasa";
    private static final String REQUIRED_VERSION = "2.11.311";
    private static final String PATCH_SOURCE =
            "https://morphe.software/add-source?github=RAZORRZR0/gtasa-de-morphe-patches&app=com.rockstargames.gtasa";
    private static final String MORPHE_HOME = "https://morphe.software";

    private TextView gameStatus;
    private TextView deviceStatus;
    private TextView progressText;
    private Button setupButton;
    private ProgressBar progress;

    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        getWindow().setStatusBarColor(getColor(R.color.sa_bg));
        getWindow().setNavigationBarColor(getColor(R.color.sa_bg));
        buildUi();
        refreshChecks();
    }

    @Override
    protected void onResume() {
        super.onResume();
        if (gameStatus != null) refreshChecks();
    }

    private void buildUi() {
        ScrollView scroll = new ScrollView(this);
        scroll.setFillViewport(true);
        scroll.setBackgroundColor(getColor(R.color.sa_bg));

        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setPadding(dp(24), dp(28), dp(24), dp(32));
        scroll.addView(root);
        setContentView(scroll);

        TextView brand = text("SAN ANDREAS REMASTERED", 22, R.color.sa_gold, true);
        root.addView(brand);

        TextView sub = text("ARM64 QUICK SETUP", 12, R.color.sa_muted, true);
        LinearLayout.LayoutParams subP = params(-2, -2);
        subP.topMargin = dp(7);
        root.addView(sub, subP);

        TextView intro = text(
                "One button to open the compatible mod setup source in Morphe.",
                15, R.color.sa_text, false);
        LinearLayout.LayoutParams introP = params(-1, -2);
        introP.topMargin = dp(28);
        root.addView(intro, introP);

        LinearLayout target = card();
        addLabel(target, "TARGET GAME", 11, R.color.sa_gold, true);
        addLabel(target, "Grand Theft Auto: San Andreas", 17, R.color.sa_text, true);
        addLabel(target, "Classic Android  •  Version 2.11.311  •  ARM64", 13, R.color.sa_muted, false);
        gameStatus = addLabel(target, "Checking installed game…", 13, R.color.sa_muted, false);
        LinearLayout.LayoutParams targetP = params(-1, -2);
        targetP.topMargin = dp(22);
        root.addView(target, targetP);

        LinearLayout device = card();
        addLabel(device, "DEVICE CHECK", 11, R.color.sa_gold, true);
        deviceStatus = addLabel(device, "Checking CPU architecture…", 13, R.color.sa_muted, false);
        LinearLayout.LayoutParams deviceP = params(-1, -2);
        deviceP.topMargin = dp(12);
        root.addView(device, deviceP);

        setupButton = new Button(this);
        setupButton.setText("START SETUP");
        setupButton.setAllCaps(false);
        setupButton.setTextSize(16);
        setupButton.setTextColor(getColor(R.color.sa_bg));
        setupButton.setBackgroundTintList(android.content.res.ColorStateList.valueOf(getColor(R.color.sa_gold)));
        setupButton.setOnClickListener(v -> openPatchSource());
        LinearLayout.LayoutParams buttonP = params(-1, dp(58));
        buttonP.topMargin = dp(26);
        root.addView(setupButton, buttonP);

        progress = new ProgressBar(this);
        progress.setIndeterminate(true);
        progress.setVisibility(View.GONE);
        LinearLayout.LayoutParams progressP = params(dp(34), dp(34));
        progressP.gravity = Gravity.CENTER_HORIZONTAL;
        progressP.topMargin = dp(17);
        root.addView(progress, progressP);

        progressText = text("", 13, R.color.sa_muted, false);
        progressText.setGravity(Gravity.CENTER);
        LinearLayout.LayoutParams progressTextP = params(-1, -2);
        progressTextP.topMargin = dp(8);
        root.addView(progressText, progressTextP);

        TextView note = text(
                "Morphe performs the actual patching and installation. In Morphe, select GTA SA Classic 2.11.311 and enable “Add CLEO script support”. Back up your saves before replacing the game.",
                12, R.color.sa_muted, false);
        LinearLayout.LayoutParams noteP = params(-1, -2);
        noteP.topMargin = dp(26);
        root.addView(note, noteP);

        TextView footer = text(
                "Unofficial community setup. No GTA SA game files or mod archives are included.",
                11, R.color.sa_muted, false);
        LinearLayout.LayoutParams footerP = params(-1, -2);
        footerP.topMargin = dp(24);
        root.addView(footer, footerP);
    }

    private void refreshChecks() {
        boolean arm64 = false;
        for (String abi : Build.SUPPORTED_ABIS) {
            if ("arm64-v8a".equals(abi)) {
                arm64 = true;
                break;
            }
        }
        deviceStatus.setText(arm64
                ? "ARM64 supported on this device."
                : "This device does not report arm64-v8a support.");

        GameInfo game = findGame();
        if (!game.installed) {
            gameStatus.setText("GTA SA Classic is not installed.");
        } else if (!REQUIRED_VERSION.equals(game.version)) {
            gameStatus.setText("Detected version " + game.version + ". Required: " + REQUIRED_VERSION + ".");
        } else if (!game.hasArm64Native) {
            gameStatus.setText("The installed game package does not expose ARM64 native libraries.");
        } else {
            gameStatus.setText("GTA SA 2.11.311 with ARM64 native libraries detected.");
        }

        boolean ready = arm64 && game.installed && REQUIRED_VERSION.equals(game.version) && game.hasArm64Native;
        setupButton.setEnabled(ready);
        setupButton.setAlpha(ready ? 1.0f : 0.45f);
    }

    private GameInfo findGame() {
        try {
            PackageManager pm = getPackageManager();
            ApplicationInfo app = pm.getApplicationInfo(GAME_PACKAGE, 0);
            PackageInfo packageInfo;
            if (Build.VERSION.SDK_INT >= 33) {
                packageInfo = pm.getPackageInfo(GAME_PACKAGE, PackageManager.PackageInfoFlags.of(0));
            } else {
                packageInfo = pm.getPackageInfo(GAME_PACKAGE, 0);
            }
            String version = packageInfo.versionName == null ? "unknown" : packageInfo.versionName;
            boolean arm64 = containsArm64Native(app);
            return new GameInfo(true, version, arm64);
        } catch (PackageManager.NameNotFoundException e) {
            return new GameInfo(false, "", false);
        }
    }

    private boolean containsArm64Native(ApplicationInfo app) {
        if (hasArm64NativeInApk(app.sourceDir)) return true;
        if (app.splitSourceDirs != null) {
            for (String split : app.splitSourceDirs) {
                if (hasArm64NativeInApk(split)) return true;
            }
        }
        return false;
    }

    private boolean hasArm64NativeInApk(String apkPath) {
        if (apkPath == null || apkPath.isEmpty()) return false;
        try (ZipFile zip = new ZipFile(apkPath)) {
            Enumeration<? extends ZipEntry> entries = zip.entries();
            while (entries.hasMoreElements()) {
                String name = entries.nextElement().getName();
                if (name.startsWith("lib/arm64-v8a/") && name.endsWith(".so")) return true;
            }
            return false;
        } catch (Exception ignored) {
            return false;
        }
    }

    private void openPatchSource() {
        if (!setupButton.isEnabled()) return;
        setupButton.setEnabled(false);
        progress.setVisibility(View.VISIBLE);
        progressText.setText("Opening the pinned ARM64 patch source…");

        Uri target = Uri.parse(PATCH_SOURCE);
        Intent intent = new Intent(Intent.ACTION_VIEW, target);
        try {
            startActivity(intent);
            progressText.setText("Patch source opened. Continue in Morphe Manager. If a webpage appears, install or open Morphe Manager first.");
        } catch (Exception noHandler) {
            try {
                startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(MORPHE_HOME)));
                progressText.setText("Install Morphe Manager, then open this setup again.");
            } catch (Exception ignored) {
                progressText.setText("Could not open Morphe. Install a browser and Morphe Manager.");
            }
        } finally {
            progress.setVisibility(View.GONE);
            refreshChecks();
        }
    }

    private LinearLayout card() {
        LinearLayout box = new LinearLayout(this);
        box.setOrientation(LinearLayout.VERTICAL);
        box.setPadding(dp(17), dp(16), dp(17), dp(16));
        android.graphics.drawable.GradientDrawable bg = new android.graphics.drawable.GradientDrawable();
        bg.setColor(getColor(R.color.sa_panel));
        bg.setCornerRadius(dp(16));
        box.setBackground(bg);
        return box;
    }

    private TextView addLabel(LinearLayout parent, String value, int size, int color, boolean bold) {
        TextView view = text(value, size, color, bold);
        parent.addView(view);
        LinearLayout.LayoutParams p = (LinearLayout.LayoutParams) view.getLayoutParams();
        p.topMargin = dp(5);
        view.setLayoutParams(p);
        return view;
    }

    private TextView text(String value, int size, int color, boolean bold) {
        TextView view = new TextView(this);
        view.setText(value);
        view.setTextColor(getColor(color));
        view.setTextSize(size);
        if (bold) view.setTypeface(android.graphics.Typeface.DEFAULT, android.graphics.Typeface.BOLD);
        return view;
    }

    private LinearLayout.LayoutParams params(int width, int height) {
        return new LinearLayout.LayoutParams(width, height);
    }

    private int dp(int value) {
        return Math.round(value * getResources().getDisplayMetrics().density);
    }

    private static final class GameInfo {
        final boolean installed;
        final String version;
        final boolean hasArm64Native;

        GameInfo(boolean installed, String version, boolean hasArm64Native) {
            this.installed = installed;
            this.version = version;
            this.hasArm64Native = hasArm64Native;
        }
    }
}
