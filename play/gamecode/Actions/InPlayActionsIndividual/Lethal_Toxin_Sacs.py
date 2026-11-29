async def lethal_toxin_sacs(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == primary_player.get_number():
        card = self.preloaded_find_card("Lethal Toxin Sacs")
        played_card = primary_player. \
            play_attachment_card_to_in_play(card, planet_pos, unit_pos, discounts=0)
        if played_card:
            primary_player.discard.remove("Lethal Toxin Sacs")
            primary_player.aiming_reticle_coords_discard = None
            self.action_cleanup()
