package de.bnbagiz.iconpack;

import android.app.Activity;
import android.graphics.Color;
import android.graphics.drawable.GradientDrawable;
import android.os.Bundle;
import android.util.TypedValue;
import android.view.Gravity;
import android.view.View;
import android.widget.GridLayout;
import android.widget.ImageView;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;

/** Zeigt alle Icons des Packs (schwarz auf hell, weiss auf dunkel) als Vorschau. */
public class MainActivity extends Activity {

    private int dp(int v) {
        return Math.round(TypedValue.applyDimension(TypedValue.COMPLEX_UNIT_DIP, v,
                getResources().getDisplayMetrics()));
    }

    private View tile(String drawableName, int bg) {
        int id = getResources().getIdentifier(drawableName, "drawable", getPackageName());
        ImageView iv = new ImageView(this);
        iv.setImageResource(id);
        iv.setPadding(dp(8), dp(8), dp(8), dp(8));
        GradientDrawable shape = new GradientDrawable();
        shape.setCornerRadius(dp(14));
        shape.setColor(bg);
        iv.setBackground(shape);
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(dp(52), dp(52));
        lp.setMargins(dp(3), dp(3), dp(3), dp(3));
        iv.setLayoutParams(lp);
        return iv;
    }

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        String[] names = getResources().getStringArray(R.array.icon_names);

        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setBackgroundColor(Color.parseColor("#121212"));
        root.setPadding(dp(12), dp(40), dp(12), dp(24));

        TextView title = new TextView(this);
        title.setText("Icon Pack · " + names.length + " Icons (schwarz + weiß)");
        title.setTextColor(Color.WHITE);
        title.setTextSize(18);
        root.addView(title);

        TextView hint = new TextView(this);
        hint.setText("Im Launcher: App lange drücken → Bearbeiten → Icon-Pack wählen.");
        hint.setTextColor(Color.parseColor("#9A9A9F"));
        hint.setTextSize(13);
        hint.setPadding(0, dp(4), 0, dp(12));
        root.addView(hint);

        GridLayout grid = new GridLayout(this);
        grid.setColumnCount(3);
        for (String n : names) {
            LinearLayout cell = new LinearLayout(this);
            cell.setOrientation(LinearLayout.HORIZONTAL);
            cell.setGravity(Gravity.CENTER);
            cell.addView(tile(n + "_black", Color.parseColor("#F4F1EC")));
            cell.addView(tile(n + "_white", Color.parseColor("#0B0B0B")));
            GridLayout.LayoutParams lp = new GridLayout.LayoutParams();
            lp.setMargins(dp(2), dp(2), dp(2), dp(2));
            cell.setLayoutParams(lp);
            grid.addView(cell);
        }
        root.addView(grid);

        ScrollView sv = new ScrollView(this);
        sv.addView(root);
        setContentView(sv);
    }
}
