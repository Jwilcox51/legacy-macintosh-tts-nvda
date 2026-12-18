import globalPluginHandler, ui
class GlobalPlugin(globalPluginHandler.GlobalPlugin):
 def script_info(self,gesture): ui.message("Legacy Macintosh TTS prototype")
 __gestures={"kb:NVDA+alt+l":"script_info"}
