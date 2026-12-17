async def elusive_escort(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction):
    _, planet_pos, unit_pos = self.reactions_needing_resolving[0].get_position_unit_triggering()
    if planet_pos == -2:
        primary_player.headquarters[unit_pos].misc_string = primary_player.cards[hand_pos]
    else:
        primary_player.get_card_given_pos(planet_pos, unit_pos).misc_string = primary_player.cards[hand_pos]
    primary_player.remove_card_from_game(primary_player.cards[hand_pos], hidden="H")
    del primary_player.cards[hand_pos]
    self.mask_jain_zar_check_reactions(primary_player, secondary_player)
    self.delete_reaction()
