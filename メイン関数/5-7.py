#メイン関数
def calculate_epicenter_distance(s_p_time_diff, vp, vs):
    """
    大森公式を使って、P波とS波の到達時間差から震源地までの距離を計算する。
    """

    if ( s_p_time_diff < 0 ):
        return(-1)

    if ( vp <= vs ):
        return(-1)
    if ( vs <= 0 ):
        return(-1)

    k = (vp * vs) / (vp - vs)
    distance = k * s_p_time_diff

    return(distance)


def main():
    # 例: S-P時間が5秒で、異なるP波/S波速度を指定
    sp_time = 5.0
    vp = 8.0
    vs = 4.5

    distance = calculate_epicenter_distance(sp_time, vp, vs)
    if ( distance>=0 ):
        print("S-P時間: %.2f秒 (Vp=%.2f, Vs=%.2f) の場合、震源地までの距離は %.2f km です。" % (sp_time, vp, vs, distance))
    else:
        print("Error")

    return(0)




main()

'''

【ポイント】
- sprintfスタイルの場合、%.2fとすることで、小数第二桁まで出力することができる。
- [参考サイト1](https://qiita.com/tomotaka_ito/items/594ee1396cf982ba9887)

'''
