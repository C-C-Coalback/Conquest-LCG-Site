async def spreading_genestealer_brood(self, name, game_update_string, primary_player, secondary_player, chosen_discard, pos_discard, reaction, current_reaction):
    if chosen_discard == int(primary_player.number):
        card = primary_player.get_card_in_discard(pos_discard)
        if card.get_is_unit() and card.check_for_a_trait("Brood", primary_player.etekh_trait):
            primary_player.add_card_to_planet(card, self.reactions_needing_resolving[0].get_planet_pos())
            primary_player.remove_card_from_discard(pos_discard)
            self.mask_jain_zar_check_reactions(primary_player, secondary_player)
            self.delete_reaction()
