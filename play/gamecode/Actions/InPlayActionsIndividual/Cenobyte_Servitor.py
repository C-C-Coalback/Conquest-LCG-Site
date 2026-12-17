async def cenobyte_servitor(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if self.action_object.chosen_first_card:
        card = primary_player.get_card_in_hand(primary_player.aiming_reticle_coords_hand)
        if card is None:
            return None
        player_getting_attachment = self.p1
        if game_update_string[1] == "2":
            player_getting_attachment = self.p2
        not_own_attachment = False
        if player_getting_attachment.number != primary_player.number:
            not_own_attachment = True
        if player_getting_attachment.attach_card(card, planet_pos, unit_pos, not_own_attachment=not_own_attachment):
            primary_player.aiming_reticle_coords_hand = None
            self.action_cleanup()
