async def awakened_geomancer(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction):
    primary_player.discard_card_from_hand(hand_pos)
    primary_player.add_resources(1)
    reaction.misc_counter = reaction.misc_counter - 1
    if reaction.misc_counter < 1:
        self.mask_jain_zar_check_reactions(primary_player, secondary_player)
        self.delete_reaction()
