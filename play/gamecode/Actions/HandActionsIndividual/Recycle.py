async def recycle(self, name, game_update_string, primary_player, secondary_player, hand_pos, card, ability, urien_rel, cost):
    if primary_player.aiming_reticle_coords_hand != int(game_update_string[2]):
        primary_player.discard_card_from_hand(int(game_update_string[2]))
        if primary_player.aiming_reticle_coords_hand is not None:
            if primary_player.aiming_reticle_coords_hand > int(game_update_string[2]):
                primary_player.aiming_reticle_coords_hand -= 1
        self.action_object.misc_counter += 1
        if self.action_object.misc_counter > 1:
            if not primary_player.harbinger_of_eternity_active:
                primary_player.discard_card_from_hand(primary_player.aiming_reticle_coords_hand)
                primary_player.aiming_reticle_coords_hand = None
            for _ in range(3):
                primary_player.draw_card()
            primary_player.resolve_played_any_event()
            self.action_cleanup()
