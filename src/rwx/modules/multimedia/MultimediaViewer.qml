import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import QtMultimedia

Rectangle {
    id: root

    required property var controller

    color: "transparent"

    MediaPlayer {
        id: player
        source: root.controller.source

        audioOutput: AudioOutput {}
        videoOutput: videoOutput

        onErrorOccurred: (error, errorString) => console.log("Player error:", errorString)
        onSourceChanged: {
            console.log("Source is now:", source);
            play();
        }
    }

    VideoOutput {
        id: videoOutput
        anchors.fill: parent
        visible: player.hasVideo
    }
}
