async def medusae_pact(self, name, game_update_string, primary_player, secondary_player, hand_pos, card, ability, urien_rel, cost):
    primary_player.discard_card_from_hand(hand_pos)
    if len(primary_player.cards) < 6:
        if not self.action_object.chosen_first_card:
            self.action_object.chosen_first_card = True
            if len(secondary_player.cards) > 5:
                self.action_object.player_with_action = secondary_player.name_player
                await self.send_update_message("Please discard down to 5 cards.")
            else:
                await primary_player.dark_eldar_event_played()
                primary_player.torture_event_played(self.action_object.action_chosen)
                primary_player.resolve_played_any_event()
                self.action_cleanup()
        else:
            await secondary_player.dark_eldar_event_played()
            secondary_player.torture_event_played(self.action_object.action_chosen)
            secondary_player.resolve_played_any_event()
            self.action_cleanup()
