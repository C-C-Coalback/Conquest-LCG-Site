async def cegorachs_jesters(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction):
    if hand_pos not in reaction.misc_misc:
        reaction.misc_misc.append(hand_pos)
    else:
        reaction.misc_misc.remove(hand_pos)
    await self.send_update_message("Currently revealing " + str(len(reaction.misc_misc)) + " cards.")
