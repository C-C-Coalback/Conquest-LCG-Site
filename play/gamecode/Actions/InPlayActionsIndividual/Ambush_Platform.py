async def ambush_platform(self, name, game_update_string, primary_player, secondary_player, player_owning_card, planet_pos, unit_pos, card_chosen, card):
    if game_update_string[1] == "1":
        player_receiving_attachment = self.p1
    else:
        player_receiving_attachment = self.p2
    if primary_player.aiming_reticle_coords_hand_2 is not None:
        hand_pos = primary_player.aiming_reticle_coords_hand_2
        card = self.preloaded_find_card(primary_player.cards[hand_pos])
        discounts = primary_player.search_hq_for_discounts("", "", is_attachment=True)
        if primary_player.get_number() == player_receiving_attachment.get_number():
            print("Playing own card")
            played_card = primary_player. \
                play_attachment_card_to_in_play(card, planet_pos, unit_pos, discounts=discounts)
            enemy_card = False
        else:
            played_card = False
            if primary_player.spend_resources(int(card.get_cost()) - discounts):
                played_card = player_receiving_attachment.play_attachment_card_to_in_play(
                    card, planet_pos, unit_pos, not_own_attachment=True)
                if not played_card:
                    primary_player.add_resources(int(card.get_cost()) - discounts, refund=True)
            enemy_card = True
        if played_card:
            if card.get_limited():
                primary_player.can_play_limited = False
            if card.check_for_a_trait("Wargear"):
                for i in range(len(primary_player.headquarters)):
                    if primary_player.get_ability_given_pos(-2, i) == "Children of the Stars":
                        self.create_reaction("Children of the Stars", primary_player.name_player,
                                             (int(primary_player.number), -2, i))
            primary_player.remove_card_from_hand(hand_pos)
            print("Succeeded (?) in playing attachment")
            primary_player.aiming_reticle_coords_hand_2 = None
            primary_player.reset_aiming_reticle_in_play(
                self.action_object.position_of_actioned_card[0],
                self.action_object.position_of_actioned_card[1])
            self.action_object.position_of_actioned_card = (-1, -1)
            self.action_cleanup()
