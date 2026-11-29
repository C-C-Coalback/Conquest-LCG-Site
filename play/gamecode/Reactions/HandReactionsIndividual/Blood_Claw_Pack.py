async def blood_claw_pack(self, name, game_update_string, primary_player, secondary_player, hand_pos, reaction, current_reaction):
    card = primary_player.get_card_in_hand(int(game_update_string[2]))
    if card is None:
        return None
    if card.check_for_a_trait("Space Wolves", primary_player.etekh_trait):
        if card.get_is_unit():
            num, planet_pos, unit_pos = self.reactions_needing_resolving[0].get_position_unit_triggering()
            primary_player.add_card_to_planet(card, planet_pos)
            primary_player.remove_card_from_hand(int(game_update_string[2]))
            self.mask_jain_zar_check_reactions(primary_player, secondary_player)
            self.delete_reaction()

